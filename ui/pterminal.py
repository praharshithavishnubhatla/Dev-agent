def stream_output(output):
    for line in str(output).split("\n"):
        print(f"[TERMINAL] {line}")
