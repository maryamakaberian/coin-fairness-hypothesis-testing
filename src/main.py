from z_test import choose_coin, toss_coin, z_test


def main():
    n = 100
    p0 = 0.5
    alpha = 0.05

    selected_coin = choose_coin()
    observations = toss_coin(selected_coin, n)

    z_score, reject_h0 = z_test(observations, p0, alpha)

    print(f"Z-score: {z_score:.3f}")

    if reject_h0:
        print("Reject the null hypothesis.")
    else:
        print("Fail to reject the null hypothesis.")

    print(f"True coin probability: {selected_coin:.3f}")


if __name__ == "__main__":
    main()