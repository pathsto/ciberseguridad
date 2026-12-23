p = package["parts"]
without_last = dict(package, parts=p[:-1])
check("the last part is missing", True, rejected(open_trip(key, public, "trip-52", without_last)))

other_order = dict(package, parts=[p[0], p[2], p[1], p[3]])
check("two parts swapped", True, rejected(open_trip(key, public, "trip-52", other_order)))

another = encrypt(key, "trip-52", "brake not used")
from_workshop = dict(package, parts=[p[0], another, p[2], p[3]])
check("a part written by the workshop", True, rejected(open_trip(key, public, "trip-52", from_workshop)))
