"""
Details about the async def syntax for path operation functions and some background about asynchronous code, concurrency, and parallelism.

If you are using third party libraries that tell you to call them with await, like:

results = await some_library()
Then, declare your path operation functions with async def like:

@app.get('/')
async def read_results():
    results = await some_library()
    return results

NB: You can only use await inside of functions created with async def.   
"""


