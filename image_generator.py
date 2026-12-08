import os
import argparse

def main():
    parser = argparse.ArgumentParser(description="Hooshai Text-to-Image Tool")
    parser.add_argument("--prompt", type=str, default="a beautiful landscape", help="Text prompt for image generation")
    parser.add_argument("--output", type=str, default="output.png", help="Output image filename")
    args = parser.parse_args()

    print(f"=== Hooshai Image Generator ===")
    print(f"Prompt: {args.prompt}")
    print(f"Output: {args.output}")
    print("Note: Ensure diffusers and torch are installed. Due to local disk constraints, "
          "online API inference or GPU runner is recommended for heavy models.")

if __name__ == "__main__":
    main()
