"""Simple circular-orbit calculator. Educational two-body approximation."""
import math

MU_EARTH = 3.986004418e14  # m^3/s^2
EARTH_RADIUS = 6_371_000   # mean radius in metres


def calculate_orbit(altitude_km: float) -> dict:
    if altitude_km <= 0:
        raise ValueError("Altitude must be greater than zero kilometres.")
    radius = EARTH_RADIUS + altitude_km * 1000
    speed = math.sqrt(MU_EARTH / radius)
    period = 2 * math.pi * math.sqrt(radius**3 / MU_EARTH)
    return {
        "altitude_km": altitude_km,
        "orbital_radius_km": radius / 1000,
        "speed_km_s": speed / 1000,
        "period_minutes": period / 60,
    }


def main() -> None:
    print("CIRCULAR ORBIT CALCULATOR (ideal two-body model)")
    try:
        altitude = float(input("Enter altitude above Earth (km): "))
        result = calculate_orbit(altitude)
    except ValueError as error:
        print(f"Input error: {error}")
        return
    print(f"Orbital radius : {result['orbital_radius_km']:.2f} km")
    print(f"Orbital speed  : {result['speed_km_s']:.3f} km/s")
    print(f"Orbital period : {result['period_minutes']:.2f} minutes")


if __name__ == "__main__":
    main()
