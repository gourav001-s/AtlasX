#!/usr/bin/env python3

import requests
import math
import argparse
from datetime import datetime
from tabulate import tabulate

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

OVERPASS_SERVERS = [
    "https://overpass-api.de/api/interpreter",
    "https://lz4.overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter"
]


# ================= Banner =================

def banner():
    print("\033[1;36m")
    print(" █████╗ ████████╗██╗      █████╗ ███████╗██╗  ██╗")
    print("██╔══██╗╚══██╔══╝██║     ██╔══██╗██╔════╝╚██╗██╔╝")
    print("███████║   ██║   ██║     ███████║███████╗ ╚███╔╝ ")
    print("██╔══██║   ██║   ██║     ██╔══██║╚════██║ ██╔██╗ ")
    print("██║  ██║   ██║   ███████╗██║  ██║███████║██╔╝ ██╗")
    print("╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝")
    print("\033[0m")
    print("\033[1;32m        ATLASX PRO - Advanced OSINT Framework\033[0m")
    print("\033[1;37m               Built by RavX\033[0m")
    print("=" * 75)


# ================= Haversine =================

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dLat = math.radians(lat2 - lat1)
    dLon = math.radians(lon2 - lon1)

    a = (math.sin(dLat/2) ** 2 +
         math.cos(math.radians(lat1)) *
         math.cos(math.radians(lat2)) *
         math.sin(dLon/2) ** 2)

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


# ================= Geocode =================

def geocode_pin(pin):
    params = {
        "q": f"{pin}, India",
        "format": "jsonv2",
        "addressdetails": 1,
        "limit": 1
    }

    headers = {"User-Agent": "AtlasX-Pro"}

    r = requests.get(NOMINATIM_URL, params=params, headers=headers, timeout=15)
    r.raise_for_status()
    results = r.json()

    if not results:
        raise ValueError("No geocoding result found")

    return results[0]


# ================= Fetch OSM =================

def fetch_osm(lat, lon, radius_km, mode):
    radius_m = int(radius_km * 1000)

    if mode == "tower":
        query = f"""
        [out:json][timeout:25];
        (
          node["man_made"~"tower|mast"](around:{radius_m},{lat},{lon});
          node["tower:type"="communication"](around:{radius_m},{lat},{lon});
          node["communication:mobile_phone"="yes"](around:{radius_m},{lat},{lon});
        );
        out body;
        """
    elif mode == "police":
        query = f"""
        [out:json][timeout:25];
        (
          node["amenity"="police"](around:{radius_m},{lat},{lon});
        );
        out body;
        """
    else:
        return []

    for server in OVERPASS_SERVERS:
        try:
            r = requests.post(server, data={"data": query}, timeout=30)
            r.raise_for_status()
            return r.json().get("elements", [])
        except requests.exceptions.RequestException:
            continue

    print("[!] All Overpass servers failed.")
    return []


# ================= Main =================

def main():
    parser = argparse.ArgumentParser(description="AtlasX Pro OSINT Tool")
    parser.add_argument("-p", "--pin", required=True, help="Target PIN Code")
    parser.add_argument("-r", "--radius", type=float, default=5, help="Search radius (KM)")
    args = parser.parse_args()

    banner()

    print("\033[1;33m[+] Resolving PIN...\033[0m\n")

    result = geocode_pin(args.pin)

    lat = float(result["lat"])
    lon = float(result["lon"])

    print("\033[1;32mLocation:\033[0m", result.get("display_name"))
    print("\033[1;32mCoordinates:\033[0m", lat, lon)
    print()

    print(f"\033[1;33m[+] Searching within {args.radius} KM...\033[0m\n")

    towers = fetch_osm(lat, lon, args.radius, "tower")
    police = fetch_osm(lat, lon, args.radius, "police")

    tower_table = []
    police_table = []

    for t in towers:
        t_lat = t["lat"]
        t_lon = t["lon"]
        distance = round(haversine(lat, lon, t_lat, t_lon), 2)
        map_link = f"https://www.google.com/maps?q={t_lat},{t_lon}"

        tower_table.append([distance, t_lat, t_lon, map_link])

    for p in police:
        p_lat = p["lat"]
        p_lon = p["lon"]
        distance = round(haversine(lat, lon, p_lat, p_lon), 2)
        map_link = f"https://www.google.com/maps?q={p_lat},{p_lon}"

        police_table.append([distance, p_lat, p_lon, map_link])

    print("\033[1;36mTOWERS FOUND:\033[0m")
    if tower_table:
        print(tabulate(tower_table, headers=["Distance(KM)", "Lat", "Lon", "Map Link"]))
    else:
        print("No telecom towers found in this radius.")

    print("\n\033[1;36mPOLICE STATIONS FOUND:\033[0m")
    if police_table:
        print(tabulate(police_table, headers=["Distance(KM)", "Lat", "Lon", "Map Link"]))
    else:
        print("No police stations found in this radius.")

    print("\n\033[1;32mScan Completed:\033[0m", datetime.now())


if __name__ == "__main__":
    main()
