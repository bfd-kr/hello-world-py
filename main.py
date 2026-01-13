"""
Hello World OpenAI API Gateway Client

This script demonstrates how to call an OpenAI-compatible API gateway
using environment variables for configuration.
"""

import os
from openai import OpenAI


def main():
    # Get configuration from environment variables
    api_key = os.environ.get("OPENAI_API_KEY")
    api_base_url = os.environ.get("OPENAI_API_URL", "https://api.openai.com/v1")

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY environment variable is required. "
            "Please set it before running this script."
        )

    # Initialize the OpenAI client with custom base URL
    client = OpenAI(
        api_key=api_key,
        base_url=api_base_url,
    )

    # Make a simple chat completion request
    print("Sending request to OpenAI API Gateway...")
    print(f"Using API URL: {api_base_url}")

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say hello world!"},
        ],
        max_tokens=100,
    )

    # Print the response
    print("\n--- Response ---")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
