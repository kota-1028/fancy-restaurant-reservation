from fancy_restaurant_reservation import main


def test_main(capsys) -> None:
    main()

    captured = capsys.readouterr()

    assert captured.out == "Fancy Restaurant Reservation System\n"
