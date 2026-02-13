import sys
import os
from dotenv import load_dotenv

load_dotenv()

from Agent.Agent import MusicStoreAgent

def interactive(agent: MusicStoreAgent):
    while True:
        try:
            question = input("You :  ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        answer = agent.ask(question, verbose=True)
        print(f"\n{answer}\n")


def main():

    agent = MusicStoreAgent()
    interactive(agent)


if __name__ == "__main__":
    main()
