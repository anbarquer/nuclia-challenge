# Nuclia code testing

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
│     ├── api
│     │     ├── deployment.yml
│     │     └── service.yml
│     ├── config.yml
│     ├── monitor
│     │     ├── deployment.yml
│     │         └── service.yml
│     ├── namespace.yml
│     ├── secret.yml
│     └── worker
│         └── deployment.yml
└── prod
    ├── api
    │     ├── deployment.yml
    │     └── service.yml
    ├── config.yml
    ├── monitor
    │     ├── deployment.yml
    │     └── service.yml
    ├── namespace.yml
    ├── secret.yml
    └── worker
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
- Worker:
  - Deployment: ``kubectl apply -f kubernetes/worker/<env>/deployment.yml``
- Monitor:
  - Deployment: ``kubectl apply -f kubernetes/worker/<env>/deployment.yml``
  - Service: ``kubectl apply -f kubernetes/api/<env>/service.yml``
- Common:
  - Secrets: ``kubectl apply -f kubernetes/<env>/secret.yml``
  - ConfigMap: ``kubectl apply -f kubernetes/<env>/config.yml``
  - Namespace: ``kubectl apply -f kubernetes/<env>/namespace.yml``

* ``env=<dev/prod>``

**IMPORTANT**: If is the first time deploying this you need to create the common K8s objects first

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
* run                            Run complete service stack from docker-compose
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
  . venv/bin/activate
  python3 -m pip install --upgrade pip poetry
  python3 -m poetry install
```

Then you can set up your local environment with some ``make`` recipes like this.

```
  make run
```

Or use the docker-compose file directly:

```
  docker-compose -f docker-compose/docker-compose.yml up --build
```

If everything goes as expected you'll see an output like this:

```
/nuclia-code-testing$ make run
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
/nuclia-code-testing$ make run
[+] Running 5/2
 ⠙ redis 8 layers [⠀⠀⠀⠀⠀⠀⠀⠀]      0B/0B      Pulling                                                                                                                                                                     32.2s
 ⠙ nucliadb 23 layers [⣿⣿⣶⣷⣿⣿⣿⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀] 256.4MB/278.3MB Pulling
```

**IMPORTANT**: There are a lot of heavyweight dependencies to be installed (e.g: ``sentence_transformers``) so be patient if is the first time getting this thing up and running.


## Challenge

### Set up local environment

Once you have your local environment up and running, in order to set up the challenge you can do the following:

* Start local stack: ``make run``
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


## CLI commands

### Add a new command

- Create a new file with the command name using underscores in ``app/core/commands` folder.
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

**IMPORTANT**: The data load is being done in 5 document batches with a 10 sec sleep between them. I know, this probably is not the best thing to do this kind of thing but for the sake of convenience and time this command loads the data like this and I didn't find any other way to do so.

## Swagger UI

If you've successfully built and run the project you can check the API docs
with [SwaggerUI](https://swagger.io/tools/swagger-ui/):

- ``/docs``
- ``/redoc``

## Code style

* This project uses PEP8 coding style - [PEP8](https://www.python.org/dev/peps/pep-0008/)
* For the sake of convenience there is an exception with the line length. It was extended to 120 characters.
  If you think this does not apply to your code style standards then edit the ``setup.cfg``file in the main project
  folder and remove the "max-line-length" line.

## Credits

This package was highly inspired in **Cookiecutter** project template.

* [Cookiecutter](https://github.com/audreyr/cookiecutter)
* **Antonio Diego Barquero Cuadrado** - [Send mail](mailto:anbarquer@gmail.com)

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


