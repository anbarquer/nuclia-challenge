# Challenge
This is a exercise to demonstrate how to build a Python HTTP API.

You are tasked with building an HTTP API to store unstructured data(text), index it
into a vector database(NucliaDB) and search it.

# Instructions
1. Write a DockerFile to build run the app locally
2. Design an HTTP API to fullfil the application requirements(See [below](#App))
3. Document how to run your solution
4. Leave us some feedback on how we can improve the challenge.

Add a file named `PROPOSAL.md` with:
- How this app should be configured/deployed in production
- How do we know the app is healthy?
- What kind of alerts might be useful in production?
- Any known bottlenecks to watch out for?


# App

Requirements:
- Extract vectors using the `sentence_transformers` library. Feel free to use something more clever if you're familiar with the technology. (example below)
- Use standalone NucliaDB installation. Stick with most simple way to run for this exercise: `docker run -it -v nucliadb-standalone:/data nuclia/nucliadb:latest`
- Use FastAPI as your web framework(we use FastAPI everywhere)
- HTTP endpoints to do the following:
    - CRUD endpoints for a resource
    - List resources
    - Perform searches
- Indexing should be doing through a message queue or event stream. Please choose the technology to integrate with.

## Extract vectors

```bash
pip install sentence_transformers
```

```python
from sentence_transformers import SentenceTransformer

vectors = encoder.encode(["My text"])[0]
```


## NucliaDB HTTP API

Docs for the API are located at: https://docs.nuclia.dev/docs/api/

## NucliaDB SDK Usage

Nuclia has an SDK you are free to use if that would be more comfortable than using
the HTTP API directly.

The docs for the SDK can be found in various places but this will get you started: https://docs.nuclia.dev/docs/nucliadb/intro

And if you want to use the sdk client directly:

```
from nucliadb_sdk.client import NucliaDBClient, FindRequest
client = NucliaDBClient(url="http://localhost:8080/api/v1/kb/<kb id>")
lient.find(FindRequest(query="Who was president of United States During WWII?"))
```

# Submission

To submit, just compress and email your solution us.
