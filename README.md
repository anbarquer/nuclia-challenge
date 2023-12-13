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

You can use [pyenv](https://github.com/pyenv/pyenv) to manage multiple python interpreters. This project uses Python **v3.11.X**

[Pyenv command examples](https://github.com/pyenv/pyenv/blob/master/COMMANDS.md)

### Poetry

Before installing any dependencies is recommended to create a Python virtual environment first.

#### Install

``` python3 -m pip install -U poetry ```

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

#### Post installation steps (optional)

Is recommended to add Docker to sudoers group in order to be able to execute docker commands without sudo [more info](https://docs.docker.com/engine/install/linux-postinstall/).

### Kubectl

You can learn how to install and configure ``kubectl``
with [this guide](https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/)

## Deployment

### K8s files

```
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

In order to deploy the new service version we're maintaining multiple folders with all the needed K8s files:

- ``kubernetes/api``: K8s files for the nuclia code testing API
- ``kubernetes/worker``: K8s files for the nuclia code testing worker
- ``kubernetes/monitor``: K8s files for the nuclia code testing flower monitor

The common files that must be used before deploying those are stored in the root folder for every environment ``dev/prod``

### Manual

First make sure you're in the correct cluster with this command:

```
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

**IMPORTANT**: If is the first time deploying this you need to create the common K8s objects first and for the worker autoscaler uses a special scaledobject so that you must install [KEDA](https://keda.sh/) in your cluster

You can apply all of them with this command but it can be error prone:

```
  for file in `find kubernetes/<env> -type f -name "*.yml"`; do kubectl apply -f $file; done
```

* ``env=<dev/prod>``

Then, you can restart the deployments with this command:

```
  kubectl rollout restart deployment `grep -rnw 'kubernetes/<env>' -e 'deployment$' | grep deployment.yml | cut -d ":" -f 4 | sort -u` -n <namespace>
```

* ``namespace=<dev/prod>``

## Local development

### Makefile

There is a ``Makefile`` with the following recipes that may help in your local development process:

```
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
* start                          Run complete service stack from docker-compose
* stop                           Stop complete local stack from docker-compose
* load-challenge-data            Load sample challenge data
```

### Local environment setup

If you have installed ``pyenv`` you can install a new interpreter with this:
```
  pyenv global 3.11
```

If everything goes well then you can create a virtualenv in your root project folder

```
  python3 -m venv env
```

Activate it and install the required dependencies:

```
  . env/bin/activate
  python3 -m pip install --upgrade pip poetry
  python3 -m poetry install
```

Then you can set up your local environment with some ``make`` recipes like this.

```
  make start
```

Or use the docker-compose file directly:

```
  docker-compose -f docker-compose/docker-compose.yml up --build
```

If everything goes as expected you'll see an output like this:

```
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

Or if it's your first time running this project the output will be like this

```
/nuclia-code-testing$ make start
[+] Running 5/2
 ⠙ redis 8 layers [⠀⠀⠀⠀⠀⠀⠀⠀]      0B/0B      Pulling                                                                                                                                                                     32.2s
 ⠙ nucliadb 23 layers [⣿⣿⣶⣷⣿⣿⣿⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀] 256.4MB/278.3MB Pulling
```

**IMPORTANT**: There are a lot of heavyweight dependencies to be installed (e.g: ``sentence_transformers``) so be patient if it's the first time getting this thing up and running.

## Challenge setup

You can check the proposal answers in the [PROPOSAL](PROPOSAL.md) file and see the challenge description in [CHALLENGE](CHALLENGE.md)

### Set up local environment

Once you have installed all the prerequisites, in order to set up the challenge you can do the following:

* Deploy local stack: ``make start``
* Load challenge data: ``make load-challenge-data``

If everything goes as expected then you will see something like this:

```
/nuclia-code-testing$ make load-challenge-data
INFO:    cli:2023-12-11 21:40:42:load.py:42:Loading a 50 row sample from ag_news dataset...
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

Then you can see the API docs in ``http://0.0.0.0:5000/docs`` and test the endpoints. For the update/creation of new documents in the knowledge box a celery worker is being used, but there is a flower monitor to see what is happening in ``http://0.0.0.0:5555``

### E2E tests

* Get all the resources for the first page:

```
    curl -X 'GET' \
      'http://0.0.0.0:5000/api/v1/resource/?page=0' \
      -H 'accept: application/json'
```

* Get all the resources for a page that does not have data:

```
    curl -X 'GET' \
      'http://0.0.0.0:5000/api/v1/resource/?page=1234' \
      -H 'accept: application/json'
```

* Get the resource with id ``f7710729003d4ae1b7fa32ee80568cbb``:

```
    curl -X 'GET' \
      'http://0.0.0.0:5000/api/v1/resource/f7710729003d4ae1b7fa32ee80568cbb/' \
      -H 'accept: application/json'
```

* Delete the resource with id ``f7710729003d4ae1b7fa32ee80568cbb``

```
    curl -X 'DELETE' \
      'http://0.0.0.0:5000/api/v1/resource/f7710729003d4ae1b7fa32ee80568cbb/' \
      -H 'accept: */*'
```

* Get the resource with id ``f7710729003d4ae1b7fa32ee80568cbb`` again and check if is returning an empty object:

```
    curl -X 'GET' \
      'http://0.0.0.0:5000/api/v1/resource/f7710729003d4ae1b7fa32ee80568cbb/' \
      -H 'accept: application/json'
```

* Create a new resource:

```
    curl -X 'POST' \
      'http://0.0.0.0:5000/api/v1/resource/' \
      -H 'accept: application/json' \
      -H 'Content-Type: application/json' \
      -d '{
      "text": "This is a text example"
    }'
```

* Access to ``http://0.0.0.0:5555``. In the tasks tab you'll see something like this:

|                  Name                  |                 UUID                 |  State  |            args             | kwargs | Result |       Received          |        Started          | Runtime   |      Worker         |
|:--------------------------------------:|:------------------------------------:|:-------:|:---------------------------:|:------:|:------:|:-----------------------:|:-----------------------:|:---------:|:-------------------:|
| app.task.resource.task_create_resource | 378d91c2-8794-4a53-9650-2a3344a655c6 | Success | ('This is a text example',) |  {}    |  None  | 2023-12-12 12:21:36.337 | 2023-12-12 12:21:36.337 |   0.76    | celery@6cf5047dea94 |


* Perform a text search:

```
    curl -X 'POST' \
      'http://0.0.0.0:5000/api/v1/search/' \
      -H 'accept: application/json' \
      -H 'Content-Type: application/json' \
      -d '{
      "query": "Who was president of United States During WWII?"
    }'
```

**IMPORTANT**: Keep in mind that if there is no data loaded that has information about US or the presidents this endpoint may not return anything or the answers won't have anything to do with the search.

* Change the contents for the resource with id ``520a205070b9433f9bf452c9528652f7``:

```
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

## Challenge feedback

* Provide a trial ``NUA_API_KEY`` for the challenge to be able to fully use all the Nuclia web app. I've created a trial account to see how this service works in production and to be able te check more features like the automatic NER or the resource management feature
* The API/SDK docs are fine and have all the information you may need to complete the challenge but, I've missed some examples like the ones you can see in the demos or notebooks (See [acknowledgments](#acknowledgments) section)
* Explain what indexing means. I've assumed that when you save/update a document using the SDK it is automatically indexed
* Maybe providing a project skeleton will ease the boilerplate and scaffolding work and ease the challenge development
* Speaking of providing a project skeleton: feel free to use this if you like it

## CLI commands

### Add a new command

- Create a new file with the command name using underscores in ``app/core/commands`` folder.
- Write a ``Typer``command using ``@app.command()``, ``@measure`` and ``@run_async`` (this last one is only needed if your command uses async calls)
- Import the command group in ``manage.py``. e.g: ``from app.core.commands.users import app as user_commands``
- Add the new command in ``manage.py`` in a new line with ``app.add_typer(user_commands, name='users')
``

### Commands

The commands will log all the messages in the standard output (console) and in a file called ``command_logs.log`` that will be stored in the project root.

#### Load challenge data

This command uses the ``datasets`` library to download and load one sample from the ``ag_news``dataset to the ``NucliaDB`` instance. It loads ``default=20, min=10, max=5000`` using the ``--size`` option you can change the sample size

```
    python3 manage.py data load-challenge-data --size 250
```

**IMPORTANT**: The data load is being done using 5 document batches with a 10 sec sleep between them. I know, this probably is not the best practice for this kind of thing but for the sake of convenience and time I did it like this. Sorry

## Caveats

* This project only manages plain text data but the database can handle other data types like links, csv files, markdown, html...
* The resource upload endpoint only can upload one text at a time. Handling payloads with lists or providing a bulk load interface can be a good improvement
* The API and the SDK can handle knowledge boxes management but this challenges creates a default one named ``nuclia-code-testing-kb``. Adding knowledge boxes management capabilities to this service can be a good feature
* The Nuclia SDK async method for listing resources [see docs](https://docs.nuclia.dev/docs/guides/nucliadb/python_nucliadb_sdk/#list_resources) always raises a validatior error so that I've used the sync version with a wrapper around ayncio so that does not block the event loop. The async version does not have pagination neither, I don't know if this is a known issue, or I'm using an outdated version
* There is a know [issue](https://github.com/celery/celery/issues/4113) with multiprocess in torch. It I've used a one process queue to solve that but if, for some reason, you need multiprocessing in your workers you'll need another solution like [this](https://github.com/UKPLab/sentence-transformers/issues/1318)

## Swagger UI

If you've successfully built and run the project you can check the API docs
with [SwaggerUI](https://swagger.io/tools/swagger-ui/):

- ``/docs``
- ``/redoc``

## Code style

* This project uses PEP8 coding style - [PEP8](https://www.python.org/dev/peps/pep-0008/)
* For the sake of convenience there is an exception with the line length. It was extended to 120 characters.
  If you think this does not apply to your code style standards then edit the ``setup.cfg``file in the main project
  folder and remove the ``max-line-length`` line.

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
