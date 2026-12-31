"""Analyze a small, illustrative vertical-landing telemetry data set."""
import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("sample_telemetry.csv")


def analyze(path: Path = DATA_FILE) -> dict:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError("Telemetry file contains no samples.")

    altitudes = [float(row["altitude_m"]) for row in rows]
    speeds = [float(row["vertical_speed_m_s"]) for row in rows]
    touchdown = rows[-1]
    return {
        "samples": len(rows),
        "max_altitude_m": max(altitudes),
        "max_descent_speed_m_s": max(abs(v) for v in speeds),
        "final_altitude_m": float(touchdown["altitude_m"]),
        "final_vertical_speed_m_s": float(touchdown["vertical_speed_m_s"]),
        "touchdown_detected": float(touchdown["altitude_m"]) <= 0.5
        and abs(float(touchdown["vertical_speed_m_s"])) <= 1.0,
    }


def main() -> None:
    result = analyze()
    print("VERTICAL LANDING TELEMETRY REPORT")
    print(f"Samples: {result['samples']}")
    print(f"Maximum altitude: {result['max_altitude_m']:.1f} m")
    print(f"Maximum descent speed: {result['max_descent_speed_m_s']:.2f} m/s")
    print(f"Final altitude: {result['final_altitude_m']:.2f} m")
    print(f"Final vertical speed: {result['final_vertical_speed_m_s']:.2f} m/s")
    print("Touchdown check:", "PASS" if result["touchdown_detected"] else "REVIEW")


if __name__ == "__main__":
    main()
