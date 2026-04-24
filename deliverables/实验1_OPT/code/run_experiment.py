from __future__ import annotations

import argparse
from pathlib import Path

from camera_calibration import (
    build_submission_package,
    calibrate_camera,
    get_experiment_data,
    write_calibration_results,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the camera calibration experiment."
    )
    parser.add_argument(
        "--group-name",
        default="OPT(One person team)",
        help="Group name used in the generated submission folder and report.",
    )
    parser.add_argument(
        "--member",
        action="append",
        dest="members",
        help="Member info line, for example: 姓名：吴若松 学号：17S23111. Repeatable.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    world_points, image_points = get_experiment_data()
    result = calibrate_camera(world_points, image_points)

    artifacts_root = Path("artifacts")
    deliverables_root = Path("deliverables")

    result_path = write_calibration_results(
        result, artifacts_root / "calibration_results.json"
    )
    package_paths = build_submission_package(
        result,
        deliverables_root,
        group_name=args.group_name,
        members=args.members,
    )

    print(f"Calibration results written to: {result_path.resolve()}")
    print(f"Submission folder: {package_paths['folder'].resolve()}")
    print(f"Report path: {package_paths['report'].resolve()}")
    print(f"Archive path: {package_paths['archive'].resolve()}")


if __name__ == "__main__":
    main()
