from main import main
import asyncio
from watchgod import run_process

def run_main():
    asyncio.run(main())

if __name__ == '__main__':
    run_process(path='.', target=run_main)