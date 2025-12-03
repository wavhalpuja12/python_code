def show_all(*args, **kwargs):
    print("Positional:", args)
    print("Keyword:", kwargs)

show_all(1, 2, 3, name="Pooja", topic="args")