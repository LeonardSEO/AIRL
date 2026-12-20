#!/usr/bin/env python3
"""Offline AIRL explorer and guarded license installer. Python 3.10+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
VARIANTS = {
    "open": ("Open", "public-model-and-credit"),
    "notrain": ("NoTrain", "no-training"),
    "commercial": ("Commercial", "noncommercial-training-only"),
    "attribution": ("Attribution", "public-credit"),
}
# SHA-256 of whitespace-normalized, single-notice license templates.
KNOWN = {
    "e49e8a2a4ca3de3ef5e59255747203e3555cadc790224d74573c404168993730": "MIT",
    "45792941a2edb996a8c45e66b57770f6688aecd2e68380bbbee0360a3d4d7591": "MITNC-1.0",
}
NOTICE = re.compile(r"^Copyright \(c\) [0-9]{4}(?:-[0-9]{4})? [^\r\n]+$", re.M)
FIELDS = ("LICENSE", "airl.json")


def identifier(variant):
    return f"AIRL-{VARIANTS[variant][0]}-1.0" + ("-draft.2" if variant == "open" else "")


def policy(variant):
    name = identifier(variant)
    publish = variant in ("open", "attribution")
    return {
        "format": "airl-policy/1",
        "draft": 2 if variant == "open" else 1,
        "identifier": name,
        "licenseRef": "LicenseRef-" + name,
        "licenseFile": "LICENSE",
        "inference": True,
        "retrievalAndFixedEmbeddings": True,
        "proprietarySoftware": True,
        "training": VARIANTS[variant][1],
        "publicCredit": publish,
        "publicModel": variant == "open",
        "publication": {
            "beforeDeploymentOrExternalSupply": True,
            "maxDaysFromFirstUpdate": 90,
            **({"checkpointIntervalDays": 90, "finalWithinDays": 30,
                "finalByNextCheckpointDeadline": True} if variant == "open" else {}),
            "minimumYears": 3,
            "whileOfferedOrDeployed": True,
            "abandonmentException": True,
        } if publish else None,
        "tdmReservation": "training-outside-section-3",
        "separatePermissionPossible": True,
    }


def render(variant, notice):
    if (not NOTICE.fullmatch(notice) or not notice.isprintable()
            or len(notice) > 250 or not notice.split(" ", 3)[-1].strip()):
        raise ValueError("Provide one copyright holder and a four-digit year.")
    template = (ROOT / "licenses" / (identifier(variant) + ".txt")).read_text("utf-8")
    token = "Copyright (c) [YEAR] [RIGHTS HOLDER]"
    if template.count(token) != 1:
        raise ValueError("Unexpected license template.")
    text = template.replace(token, notice)
    return {"LICENSE": text, "airl.json": json.dumps(policy(variant), indent=2) + "\n"}


def read_files(root, *, reviewing=False):
    if not root.is_dir():
        raise ValueError("Choose an existing directory.")
    for p in root.iterdir():
        if p.name.casefold() in {"license", "airl.json"}:
            if p.name not in FIELDS or p.is_symlink() or not p.is_file():
                raise ValueError(f"Refusing ambiguous path: {p.name}")
        elif not reviewing and re.fullmatch(r"licen[cs]es?(?:[._-].*)?|copying.*|unlicense", p.name, re.I):
            raise ValueError(f"Additional terms found: {p.name}. Review manually.")
    return {f: (root / f).read_bytes() for f in FIELDS if (root / f).exists()}


def identify(text):
    notices = NOTICE.findall(text)
    if len(notices) != 1:
        raise ValueError("Expected one copyright notice. Review rights manually.")
    normal = " ".join(NOTICE.sub("COPYRIGHT", text).split())
    kind = KNOWN.get(hashlib.sha256(normal.encode()).hexdigest())
    if not kind:
        raise ValueError("Unknown or mixed license. No automatic migration.")
    return kind, notices[0]


def check(root, required=None):
    files = read_files(root, reviewing=True)
    if len(files) != 2:
        raise ValueError("Expected LICENSE and airl.json.")
    text = files["LICENSE"].decode().replace("\r\n", "\n")
    notices = NOTICE.findall(text)
    if len(notices) == 1:
        for variant in VARIANTS:
            if required and variant != required:
                continue
            expected = render(variant, notices[0])
            if (text == expected["LICENSE"]
                    and files["airl.json"].decode().replace("\r\n", "\n") == expected["airl.json"]):
                print(f"OK  {identifier(variant)}  LICENSE + airl.json")
                return
    raise ValueError("License or policy differs from the expected canonical pair.")


def tracked(root):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE)
    if (Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != root
            or git("status", "--porcelain")
            or git("show", "HEAD:LICENSE") != (root / "LICENSE").read_bytes()):
        raise ValueError("Replacement requires a clean Git root with LICENSE identical to HEAD.")


def write_pair(root, prior, result):
    with tempfile.TemporaryDirectory(dir=root, prefix=".airl-") as tmp:
        staged = Path(tmp) / "LICENSE"
        staged.write_bytes(result["LICENSE"].encode())
        if read_files(root) != prior:
            raise ValueError("Files changed during review. Retry.")
        with (root / "airl.json").open("xb") as file:
            try:
                file.write(result["airl.json"].encode())
                file.flush()
            except BaseException:
                file.close()
                (root / "airl.json").unlink()
                raise
        try:
            if prior:
                os.replace(staged, root / "LICENSE")
            else:
                os.link(staged, root / "LICENSE")
        except BaseException:
            (root / "airl.json").unlink()
            raise


def apply(args):
    root = args.directory.resolve()
    prior = read_files(root)
    if "airl.json" in prior:
        raise ValueError("Existing policy. Use check or review manually.")
    if prior:
        label, notice = identify(prior["LICENSE"].decode().replace("\r\n", "\n"))
        if args.holder is not None or args.year is not None or args.replace != label:
            raise ValueError(f"Found {label}. Use --replace {label} without --holder or --year.")
        if args.write:
            tracked(root)
    else:
        if args.replace or not args.holder or not args.year or not 1000 <= args.year <= 9999:
            raise ValueError("New project: specify --year YYYY and --holder NAME.")
        label, notice = "unlicensed", f"Copyright (c) {args.year} {args.holder}"
    result = render(args.variant, notice)
    print(f"{label} -> {identifier(args.variant)}   (public draft {policy(args.variant)['draft']})")
    print(notice)
    print("Review rights, nested licenses, README badges and package metadata.")
    if args.write:
        if not args.confirm_rights:
            raise ValueError("Confirm authority for all covered material with --confirm-rights.")
        write_pair(root, prior, result)
        print("Wrote LICENSE + airl.json locally. Review before committing.")
    else:
        print("Preview only. No files written.")


def demo(variant):
    print(f"{identifier(variant)}  /  public draft {policy(variant)['draft']}")
    print("Ship a closed-source app      Allowed")
    print("Use a coding agent or RAG     Allowed")
    for title, key in [("Train an open model", "open"), ("Train a closed model", "closed")]:
        result = {
            "open": "Publish model + credit" if key == "open" else "Ask permission",
            "notrain": "Ask permission",
            "commercial": "Ask if commercial",
            "attribution": "Publish credit",
        }[variant]
        print(f"{title:30}{result}")
    print("Read section 3 for conditions and deadlines.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("demo", "apply", "check"):
        sub = commands.add_parser(name)
        if name != "demo":
            sub.add_argument("directory", type=Path)
        sub.add_argument("--variant", choices=VARIANTS, default=None if name == "check" else "open")
        if name == "apply":
            sub.add_argument("--holder")
            sub.add_argument("--year", type=int)
            sub.add_argument("--replace", choices=KNOWN.values())
            sub.add_argument("--write", action="store_true")
            sub.add_argument("--confirm-rights", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "demo":
            demo(args.variant)
        elif args.command == "check":
            check(args.directory.resolve(), args.variant)
        else:
            apply(args)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
