def compute_mle_eval(p, f_evals, r):

    l = len(r)
    assert len(f_evals) == 2 ** l, "f_evals 的长度必须为 2^l"

    r1, r2, r3 = r
    chi_table = [
        (1 - r1) * (1 - r2) * (1 - r3),
        (1 - r1) * (1 - r2) * r3,
        (1 - r1) * r2 * (1 - r3),
        (1 - r1) * r2 * r3,
        r1 * (1 - r2) * (1 - r3),
        r1 * (1 - r2) * r3,
        r1 * r2 * (1 - r3),
        r1 * r2 * r3,
    ]

    for i in range(len(chi_table)):
        chi_table[i] = chi_table[i] % p
        chi_table[i] = chi_table[i] * f_evals[i] % p

    sum_chi = sum(chi_table)
    return sum_chi % p



if __name__ == "__main__":
    p_prime = 11
    # 按照字典序排列的 8 个顶点求值
    f_values = [1, 5, 2, 6, 3, 7, 4, 8]

    r_vector = (2, 4, 6)

    ans = compute_mle_eval(p_prime, f_values, r_vector)
    print(f"在域 F_{p_prime} 中，多线性扩展在点 {r_vector} 处的值为: {ans}")

