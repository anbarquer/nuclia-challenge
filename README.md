# Nuclia challenge solution

## Contents

* [Prerequisites](#prerequisites)
* [Deployment](#deployment)
* [Local development](#local-development)
* [Challenge setup](#challenge-setup)
* [Challenge feedback](#acknowledgments)
* [CLI commands](#cli-commands)
* [Caveats](#caveats)
* [Swagger UI](#swagger-ui)
* [Code style](#code-style)
* [License](#license)
* [Versioning](#versioning)
* [Acknowledgments](#acknowledgments)


## Prerequisites

### Python

You can use [pyenv](https://github.com/pyenv/pyenv) to manage multiple Python interpreters. This project uses Python **v3.11.X**

[Pyenv command examples](https://github.com/pyenv/pyenv/blob/master/COMMANDS.md)

### Poetry

Before installing any dependencies, it is recommended to create a Python virtual environment first.

#### Install

```bash
python3 -m pip install -U poetry
```

[More info](https://python-poetry.org/docs/#installation)

#### Usage

* Activate the virualenv run: ``poetry shell``
* Deactivate virtualenv: ``exit``
* Install all dependencies: ``poetry install``
* Install only production dependencies: ``poetry install --only main``

### Docker

#### Install

Install Docker using this [guide](https://docs.docker.com/engine/install/).

### Compose plugin

Install Compose plugin using this [guide](https://docs.docker.com/compose/install/linux/)

#### Post-installation steps (optional)

It is recommended to add Docker to the sudoers group to be able to execute Docker commands without sudo [more info](https://docs.docker.com/engine/install/linux-postinstall/).

### Kubectl

Learn how to install and configure ``kubectl`` with [this guide](https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/)

## Deployment

### K8s files

```plaintext
kubernetes/
├── dev
│   ├── api
│   │   ├── autoscaler.yml
│   │   ├── deployment.yml
│   │   └── service.yml
│   ├── config.yml
│   ├── monitor
│   │   ├── deployment.yml
│   │   └── service.yml
│   ├── namespace.yml
│   ├── secret.yml
│   └── worker
│       ├── autoscaler.yml
│       └── deployment.yml
└── prod
    ├── api
    │   ├── autoscaler.yml
    │   ├── deployment.yml
    │   └── service.yml
    ├── config.yml
    ├── monitor
    │   ├── deployment.yml
    │   └── service.yml
    ├── namespace.yml
    ├── secret.yml
    └── worker
        ├── autoscaler.yml
        └── deployment.yml
```

To deploy the new service version, maintain multiple folders with all the needed K8s files:

- ``kubernetes/api``: K8s files for the nuclia code testing API
- ``kubernetes/worker``: K8s files for the nuclia code testing worker
- ``kubernetes/monitor``: K8s files for the nuclia code testing flower monitor

The common files that must be used before deploying those are stored in the root folder for every environment ``dev/prod``

### Manual

First, make sure you're in the correct cluster with this command:

```bash
kubectl config current-context
```

**IMPORTANT**: Use this command before applying any manifest because you may be deploying in the wrong cluster

You can deploy this service following these steps one by one. The files are duplicated for each environment ``dev/prod``

- API:
  - Deployment: ``kubectl apply -f kubernetes/api/<env>/deployment.yml``
  - Service: ``kubectl apply -f kubernetes/api/<env>/service.yml``
  - HPA: ``kubectl apply -f kubernetes/api/<env>/autoscaler.yml``
- Worker:
  - Deployment: ``kubectl apply -f kubernetes/worker/<env>/deployment.yml``
  - HPA: ``kubectl apply -f kubernetes/api/<env>/autoscaler.yml``
- Monitor:
  - Deployment: ``kubectl apply -f kubernetes/worker/<env>/deployment.yml``
  - Service: ``kubectl apply -f kubernetes/api/<env>/service.yml``
- Common:
  - Secrets: ``kubectl apply -f kubernetes/<env>/secret.yml``
  - ConfigMap: ``kubectl apply -f kubernetes/<env>/config.yml``
  - Namespace: ``kubectl apply -f kubernetes/<env>/namespace.yml``

* ``env=<dev/prod>``

**IMPORTANT**: If this is the first time deploying this, you need to create the common K8s objects first. For the worker autoscaler, use a special scaled object so that you must install [KEDA](https://keda.sh/) in your cluster

You can apply all of them with this command, but it can be error-prone:

```bash
for file in `find kubernetes/<env> -type f -name "*.yml"`; do kubectl apply -f $file; done
```

* ``env=<dev/prod>``

Then, restart the deployments with this command:

```bash
kubectl rollout restart deployment `grep -rnw 'kubernetes/<env>' -e 'deployment$' | grep deployment.yml | cut -d ":" -f 4 | sort -u` -n <namespace>
```

* ``namespace=<dev/prod>``

## Local development

### Makefile

There is a ``Makefile`` with the following recipes that may help in your local development process:

```plaintext
* clean                          Remove all build, test, coverage and Python artifacts
* clean-build                    Remove build artifacts
* clean-pyc                      Remove Python file artifacts
* clean-test                     Remove test and coverage artifacts
* lint                           Analyze code with flake8
* coverage                       Code coverage
* test                           Run tests with pytest
* requirements                   Install requirements (main only)
* requirements-dev               Install all requirements
* docker-build                   Build Docker image for the API service
* docker-run                     Run Docker image for the API service
* start                          Run the complete service stack from docker-compose
* stop                           Stop the complete local stack from docker-compose
* load-challenge-data            Load sample challenge data
```

### Local environment setup

If you have installed ``pyenv``, you can install a new interpreter with this:

```bash
pyenv global 3.11
```

If everything goes well, then you can create a virtualenv in your root project folder:

```bash
python3 -m venv env
```

Activate it and install the required dependencies:

```bash
. env/bin/activate
python3 -m pip install --upgrade pip poetry
python3 -m poetry install --no-root
```

Then you can set up your local environment with some ``make`` recipes like this:

```bash
make start
```

Or use the docker-compose file directly:

```bash
docker-compose -f docker-compose/docker-compose.yml up --build
```

If everything goes as expected, you'll see an output like this:

```plaintext
/nuclia-code-testing$ make start
[+] Building 1.8s (12/23)                                                                                                                                                                                       docker:default
 => [api internal] load .dockerignore                                                                                                                                                                                     0.0s
 => => transferring context: 228B                                                                                                                                                                                         0.0s
 => [api internal] load build definition from Dockerfile                                                                                                                                                                  0.0s
 => => transferring dockerfile: 1.48kB                                                                                                                                                                                    0.0s
 => [api internal] load metadata for docker.io/library/python:3.11-slim                                                                                                                                                   0.9s
 => [worker internal] load .dockerignore                                                                                                                                                                                  0.0s
 => => transferring context: 228B                                                                                                                                                                                         0.0s
 => [worker internal] load build definition from Dockerfile                                                                                                                                                               0.0s
 => => transferring dockerfile: 1.48kB                                                                                                                                                                                    0.0s
 => [worker internal] load build context
 ( ... )
```

Or, if it's your first time running this project, the output will be like this:

```plaintext
/nuclia-code-testing$ make start
[+] Running 5/2
 ⠙ redis 8 layers [⠀⠀⠀⠀⠀⠀⠀⠀]      0B/0B      Pulling                                                                                                                                                                     32.2s
 ⠙ nucliadb 23 layers [⣿⣿⣶⣷⣿⣿⣿⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀] 256.4MB/278.3MB Pulling
```

**IMPORTANT**: There are a lot of heavyweight dependencies to be installed (e.g. `sentence_transformers`), so be patient if it's the first time getting this thing up and running.

## Challenge setup

You can check the proposal answers in the [PROPOSAL](PROPOSAL.md) file and see the challenge description in [CHALLENGE](CHALLENGE.md).

### Set up local environment

Once you have installed all the prerequisites, to set up the challenge, you can do the following:

* Deploy local stack: ``make start``
* Load challenge data: ``make load-challenge-data``

If everything goes as expected, you will see something like this:

```plaintext
/nuclia-code-testing$ make load-challenge-data
INFO:    cli:2023-12-11 21:40:42:load.py:42:Loading a 50 row sample from ag_news dataset...
Vectorset is not created, we will create it for you
INFO:    cli:2023-12-11 21:40:47:load.py:27:There are 5 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:40:58:load.py:27:There are 10 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:41:09:load.py:27:There are 15 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:41:20:load.py:27:There are 20 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:41:31:load.py:27:There are 25 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:41:43:load.py:27:There are 30 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:41:54:load.py:27:There are 35 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:42:05:load.py:27:There are 40 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:42:16:load.py:27:There are 45 items already sent into the processing queue. Please wait...
INFO:    cli:2023-12-11 21:42:28:load.py:57:Knowledge box created and loaded with sample data. UUID: a829645e-8b92-466f-832d-427a5b559c1c - slug: nuclia-code-testing-kb
INFO:    cli:2023-12-11 21:42:28:__init__.py:23:DONE. Elapsed: 0:01:45.228829
```

Then you can see the API docs at ``http://0.0.0.0:5000/docs`` and test the endpoints. For the update/creation of new documents in the knowledge box, a celery worker is being used, but there is a flower monitor to see what is happening at ``http://0.0.0.0:5555``

### E2E tests

* Get all the resources for the first page:

```bash
curl -X 'GET' \
  'http://0.0.0.0:5000/api/v1/resource/?page=0' \
  -H 'accept: application/json'
```

* Get all the resources for a page that does not have data:

```bash
curl -X 'GET' \
  'http://0.0.0.0:5000/api/v1/resource/?page=1234' \
  -H 'accept: application/json'
```

* Get the resource with id ``f7710729003d4ae1b7fa32ee80568cbb``:

```bash
curl -X 'GET' \
  'http://0.0.0.0:5000/api/v1/resource/f7710729003d4ae1b7fa32ee80568cbb/' \
  -H 'accept: application/json'
```

* Delete the resource with id ``f7710729003d4ae1b7fa32ee80568cbb``

```bash
curl -X 'DELETE' \
  'http://0.0.0.0:5000/api/v1/resource/f7710729003d4ae1b7fa32ee80568cbb/' \
  -H 'accept: */*'
```

* Get the resource with id ``f7710729003d4ae1b7fa32ee80568cbb`` again and check if is returning an empty object:

```bash
curl -X 'GET' \
  'http://0.0.0.0:5000/api/v1/resource/f7710729003d4ae1b7fa32ee80568cbb/' \
  -H 'accept: application/json'
```

**IMPORTANT**: Keep in mind that if your local setup does not have that ID, the tests won't be executed as expected. So, feel free to change the resource identifier to a value that you can ensure you have in your local setup.

* Create a new resource:

```bash
curl -X 'POST' \
  'http://0.0.0.0:5000/api/v1/resource/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "text": "This is a text example"
}'
```

* Access to ``http://0.0.0.0:5555``. In the tasks tab, you'll see something like this:

|                  Name                  |                 UUID                 |  State  |            args             | kwargs | Result |       Received          |        Started          | Runtime   |      Worker         |
|:--------------------------------------:|:------------------------------------:|:-------:|:---------------------------:|:------:|:------:|:-----------------------:|:-----------------------:|:---------:|:-------------------:|
| app.task.resource.task_create_resource | 378d91c2-8794-4a53-9650-2a3344a655c6 | Success | ('This is a text example',) |  {}    |  None  | 2023-12-12 12:21:36.337 | 2023-12-12 12:21:36.337 |   0.76    | celery@6cf5047dea94 |


* Perform a text search:

```bash
curl -X 'POST' \
  'http://0.0.0.0:5000/api/v1/search/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "query": "Who was president of United States During WWII?"
}'
```

**IMPORTANT**: Keep in mind that if there is no data loaded that has information about the US or the presidents, this endpoint may not return anything or the answers won't have anything to do with the search.

* Change the contents for the resource with id ``520a205070b9433f9bf452c9528652f7``:

```bash
curl -X 'PATCH' \
  'http://0.0.0.0:5000/api/v1/resource/520a205070b9433f9bf452c9528652f7/' \
  -H 'accept: */*' \
  -H 'Content-Type: application/json' \
  -d '{
  "text": "This is a text example"
}'
```

* Access to ``http://0.0.0.0:5555``. In the tasks tab you'll see something like this:


|                  Name                  |                 UUID                 |  State  |                  args                                | kwargs | Result |       Received          |        Started          | Runtime   |      Worker         |
|:--------------------------------------:|:------------------------------------:|:-------:|:----------------------------------------------------:|:------:|:------:|:-----------------------:|:-----------------------:|:---------:|:-------------------:|
| app.task.resource.task_update_resource | 5474cbaf-5dfc-4d02-8474-6a08c8c94a2a | Success | ('520a205070b9433f9bf452c9528652f7', 'This is a text |  {}    |  None  | 2023-12-12 12:53:30.883 | 2023-12-12 12:53:30.884 |   0.46    | celery@6cf5047dea94 |
| app.task.resource.task_create_resource | 378d91c2-8794-4a53-9650-2a3344a655c6 | Success |             ('This is a text example',)              |  {}    |  None  | 2023-12-12 12:21:36.337 | 2023-12-12 12:21:36.337 |   0.76    | celery@6cf5047dea94 |

### Add NUA_API_KEY (optional)

If you have a NUA_API_KEY and you want to use it rename ``.nua-key.example`` to ``.nua-key`` and uncomment the nucliadb ``env_file`` property in ``docker-compose/docker-compose.yml``

## Challenge feedback

* Provide a trial ``NUA_API_KEY`` for the challenge to be able to fully use all the Nuclia web app. I've created a trial account to see how this service works in production and to be able to check more features like the automatic NER or the resource management feature.
* The API/SDK docs are fine and have all the information you may need to complete the challenge, but I've missed some examples like the ones you can see in the demos or notebooks (See [acknowledgments](#acknowledgments) section).
* Explain what indexing means. I've assumed that when you save/update a document using the SDK, it is automatically indexed.
* Document what properties from the payload you want to expose in the payload for the resources.
* Maybe providing a project skeleton will ease the boilerplate and scaffolding work and ease the challenge development.
* Speaking of providing a project skeleton: feel free to use this if you like it.

## CLI commands

### Add a new command

- Create a new file with the command name using underscores in ``app/core/commands`` folder.
- Write a ``Typer``command using ``@app.command()``, ``@measure`` and ``@run_async`` (this last one is only needed if your command uses async calls)
- Import the command group in ``manage.py``. e.g: ``from app.core.commands.users import app as user_commands``
- Add the new command in ``manage.py`` on a new line with ``app.add_typer(user_commands, name='users')``

### Commands

The commands will log all messages to the standard output (console) and to a file called ``command_logs.log``, which will be stored in the project root.

#### Load challenge data

This command uses the ``datasets`` library to download and load one sample from the ``ag_news`` dataset into the ``NucliaDB`` instance. It loads with parameters ``default=20, min=10, max=5000`` using the ``--size`` option, allowing you to change the sample size:

```bash
python3 manage.py data load-challenge-data --size 250
```

**IMPORTANT**: Data loading is performed using 5 document batches with a 10-second sleep between them. While this may not be the best practice, it was done for convenience and time considerations. Sorry for that.

## Caveats

* This project manages only plain text data, but the database can handle other data types such as links, CSV files, Markdown, HTML, etc.
* The resource upload endpoint can only upload one text at a time. Enhancing it to handle payloads with lists or providing a bulk load interface would be a useful feature.
* The API and the SDK can handle knowledge boxes management, but this challenge creates a default one named ``nuclia-code-testing-kb``. Adding knowledge boxes management capabilities to this service would be an improvement.
* The Nuclia SDK async method for listing resources [see docs](https://docs.nuclia.dev/docs/guides/nucliadb/python_nucliadb_sdk/#list_resources) always raises a validator error. Therefore, the sync version with a wrapper around asyncio is used to avoid blocking the event loop. The async version does not support pagination; it is unclear if this is a known issue or if an outdated version is being used.
* The returned payloads for the resources are exposed completely as they come from the SDK. Maybe is a good improvement to select what properties we may expose por every resource.
* There is a known [issue](https://github.com/celery/celery/issues/4113) with multiprocess in Torch. To address this, a one-process queue is used. If, for some reason, you need multiprocessing in your workers, you may require an alternative solution like [this](https://github.com/UKPLab/sentence-transformers/issues/1318).

## Swagger UI

If you have successfully built and run the project, you can check the API docs with [SwaggerUI](https://swagger.io/tools/swagger-ui/):

- ``/docs``
- ``/redoc``

## Code style

* This project follows the PEP8 coding style - [PEP8](https://www.python.org/dev/peps/pep-0008/)
* For the sake of convenience, there is an exception with the line length, extended to 120 characters. If this does not align with your code style standards, edit the ``setup.cfg`` file in the main project folder and remove the ``max-line-length`` line.

## License

This project is licensed under the MIT license - see the [LICENSE](LICENSE) file for details.

## Versioning

We use [SemVer](http://semver.org/) for versioning. The project is configured with [bump2version](https://pypi.org/project/bump2version/) so that you can version this project using the provided guide.

## Acknowledgments

* Open source community
* [License chooser](https://choosealicense.com/)
* [Open Sourcing a Python Project the Right Way](https://jeffknupp.com/blog/2013/08/16/open-sourcing-a-python-project-the-right-way/)
* [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
* [NucliaDB notebooks](https://github.com/nuclia/nucliadb/tree/main/docs/notebooks)
* [NucliaDB Python SDK docs](https://docs.nuclia.dev/docs/guides/nucliadb/python_nucliadb_sdk)
* [NucliaDB API docs](https://docs.nuclia.dev/docs/api)
* [NucliaDB demos](https://github.com/nuclia/demos)
* [Sentence transformers models](https://www.sbert.net/docs/pretrained_models.html)
* [Sentence transformers issues in Celery](https://github.com/celery/celery/issues/4113)
* [Sentence transformers pretrained models reference](https://www.sbert.net/docs/pretrained_models.html)


