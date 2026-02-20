
import argparse




def main():
    try:
        arg = argparse.ArgumentParser(description="nmea-2000 decoder.")
        arg.add_argument(
            "--source",
            help="nmea 2000 listener source.",
            choices=["udp", "tcp", "serial"],
            type=str, required=True
        )

        # Serial option
        arg.add_argument("--baudrate", type=int, help="serial baudrate.", default=9600)

        # Network option
        arg.add_argument("--ip", type=str, help="ip address.", default="127.0.0.1")
        arg.add_argument("--port", type=int, help="port.", default=5000)
        arg.add_argument("--timeout", type=int, help="timeout by seconds.", default=10)

        print(arg.parse_args())
    except Exception as e:
        print(e)


if __name__ == '__main__':
    main()




