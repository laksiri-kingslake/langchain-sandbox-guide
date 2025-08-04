
"""Simple sandbox for testing purposes."""

from langchain_sandbox import PyodideSandbox

import asyncio

async def main():
    sandbox = PyodideSandbox(
        # allow pyodide to install python packages that might be needed
        allow_net=True,
    )
#     code = """
# import micropip
# await micropip.install('numpy')
# import numpy as np
# x = np.array([1, 2, 3])
# print(x)
# """

    code = """
print("Hello from the sandbox!")
"""
    # Execute the code in the sandbox
    result = await sandbox.execute(code)
    print(result)

if __name__ == "__main__":
    asyncio.run(main())

