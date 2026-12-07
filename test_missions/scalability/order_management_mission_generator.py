"""Generate order_management mission JSON files."""

import argparse
import json
from pathlib import Path
from random import Random


SCAN_AREA = (5, 5)
PACK_AREA = (8, 8)
DELIVER_AREA = (10, 10)
SHELF_POSITIONS = [
    (x, y)
    for x in range(1, 9)
    for y in range(9)
    if (x, y) not in (SCAN_AREA, PACK_AREA, DELIVER_AREA)
]


def task(name, arguments, **params):
    return {"name": name, "label": f"{name}({','.join(arguments)})", "params": params}


def position(coordinates):
    x, y = coordinates
    return {"x": x, "y": y}


def build_mission(mission_number, size, rng):
    """Build a mission with one three-fragment segment per object."""
    if mission_number < 1 or size < 1:
        raise ValueError("Mission number and size must be positive.")

    mission_name = f"m{mission_number}"
    fragments = []

    def add_fragment(tasks, wait, segment=""):
        fragments.append({
            "id": f"f{mission_name}-{len(fragments) + 1}",
            "wait": wait,
            "tasks": tasks,
            "segment": segment,
        })

    scan_position = position(SCAN_AREA)
    pack_position = position(PACK_AREA)
    deliver_position = position(DELIVER_AREA)
    objects = [f"o{index}-{mission_number}" for index in range(1, size + 1)]
    ready_for_packing = []
    package_weight = 0

    for index, object_id in enumerate(objects, start=1):
        segment = f"s{index}"
        shelf_position = position(rng.choice(SHELF_POSITIONS))
        weight = rng.randint(2, 10)
        package_weight += weight

        scan_destination = (object_id, "scan_area")
        place_at_scan = task("place", scan_destination, **scan_position, weight=weight)
        add_fragment([
            task("pick", (object_id, "shelf"), **shelf_position, weight=weight),
            task("move_to", scan_destination, **scan_position),
            place_at_scan,
        ], [], segment)

        scan = task("scan", (object_id,))
        add_fragment([scan], [place_at_scan["label"]], segment)

        pack_destination = (object_id, "pack_area")
        place_at_pack = task("place", pack_destination, **pack_position, weight=weight)
        add_fragment([
            task("pick", scan_destination, **scan_position, weight=weight),
            task("move_to", pack_destination, **pack_position),
            place_at_pack,
        ], [scan["label"]], segment)
        ready_for_packing.append(place_at_pack["label"])

    pack = task("pack", objects, items=size)
    add_fragment([pack], ready_for_packing)

    package_id = f"p{mission_number}"
    add_fragment([
        task("load_pack", (package_id,), **pack_position, weight=package_weight),
        task("move_to", (package_id, "deliver_area"), **deliver_position),
        task("unload_pack", (package_id,), **deliver_position, weight=package_weight),
    ], [pack["label"]])

    return {"mission": mission_name, "priority": 1, "fragments": fragments}


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sizes", type=positive_int, nargs="+", help="object count per mission")
    parser.add_argument(
        "--start", type=positive_int, default=9, help="first mission number (default: 9)"
    )
    parser.add_argument("--seed", type=int, help="seed for reproducible positions and weights")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "test_missions",
        help="destination directory (default: the repository's test_missions directory)",
    )
    args = parser.parse_args()

    rng = Random(args.seed)
    outputs = [
        (args.output_dir / f"order_management_{number}_size{size}.json", number, size)
        for number, size in enumerate(args.sizes, start=args.start)
    ]
    try:
        for path, _, _ in outputs:
            if path.exists() or path.is_symlink():
                parser.error(f"output file already exists: {path}")
        args.output_dir.mkdir(parents=True, exist_ok=True)
        for path, number, size in outputs:
            mission = build_mission(number, size, rng)
            with path.open("x", encoding="utf-8") as output:
                json.dump(mission, output, indent=4)
                output.write("\n")
            print(path)
    except OSError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
