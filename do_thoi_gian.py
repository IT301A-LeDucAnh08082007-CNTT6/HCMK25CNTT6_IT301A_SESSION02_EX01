import timeit
from doi_soat import same_orders_v1, same_orders_v2

for n in [1000, 2000, 4000]:
    ours = [f"DH{i:06d}" for i in range(n)]
    carrier = [f" dh{i:06d} " for i in range(n - 1, -1, -1)]

    t1 = timeit.timeit(lambda: same_orders_v1(ours, carrier), number=3) / 3
    t2 = timeit.timeit(lambda: same_orders_v2(ours, carrier), number=100) / 100
    print(f"n = {n}: same_orders_v1 {t1 * 1000:.1f} ms, same_orders_v2 {t2 * 1000:.3f} ms")