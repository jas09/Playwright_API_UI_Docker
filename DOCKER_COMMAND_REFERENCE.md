# Docker Command Reference

**Project:** `Playwright_API_UI`\
**Platform:** Windows 11 + Docker Desktop (Linux containers)

This document records the Docker commands and configuration used to
build and run the Playwright + pytest automation project inside a Linux
container.

## 1. Verify Docker installation

Check Docker version:

``` powershell
docker --version
```

Check the Docker engine operating system:

``` powershell
docker info --format "{{.OSType}}"
```

Expected output:

``` text
linux
```

Verify Docker can download and run an image:

``` powershell
docker run --rm hello-world
```

**Purpose:** Confirms Docker Desktop and the Docker engine are working.

## 2. Docker configuration files

### Dockerfile

Location:

``` text
D:\Projects\Playwright_API_UI\Dockerfile
```

Contents:

``` dockerfile
FROM mcr.microsoft.com/playwright/python:v1.65.2-noble

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["pytest", "-v", "-s"]
```

### `.dockerignore`

Location:

``` text
D:\Projects\Playwright_API_UI\.dockerignore
```

Contents:

``` text
.venv/
__pycache__/
.pytest_cache/
.git/
.idea/
.vscode/
allure-results/
test-results/
```

**Purpose:** Excludes unnecessary files from the Docker build context.
The Allure output directory is mounted separately when tests run so
results persist on Windows.

## 3. Build the Docker image

Navigate to the project:

``` powershell
cd D:\Projects\Playwright_API_UI
```

Build the image:

``` powershell
docker build -t playwright-automation:v1 .
```

Explanation:

  Component                 Meaning
  ------------------------- ------------------------------------
  `docker build`            Builds an image
  `-t`                      Assigns a name and tag
  `playwright-automation`   Image name
  `v1`                      Image version/tag
  `.`                       Current directory as build context

Rebuild the image after changing dependencies or project files that are
copied into the image.

## 4. Verify the Docker image

List images:

``` powershell
docker images
```

Inspect the image:

``` powershell
docker image inspect playwright-automation:v1
```

Check its size:

``` powershell
docker image ls playwright-automation:v1
```

## 5. Verify Python and pytest inside Docker

Check pytest version:

``` powershell
docker run --rm playwright-automation:v1 pytest --version
```

Check pytest-asyncio:

``` powershell
docker run --rm playwright-automation:v1 pip show pytest-asyncio
```

List installed Python packages:

``` powershell
docker run --rm playwright-automation:v1 pip list
```

These commands run inside temporary containers and do not change the
Python installation on Windows.

## 6. Run tests inside Docker

### Run the default pytest suite

``` powershell
docker run --rm playwright-automation:v1 pytest -v -s
```

### Run a specific test file

``` powershell
docker run --rm playwright-automation:v1 pytest test_framework_web_api.py -v
```

### Run with the project's browser and URL options

``` powershell
docker run --rm playwright-automation:v1 pytest test_framework_web_api.py --browser_name chromium --url_key Login --headless -v
```

### Run with parallel workers and retries

``` powershell
docker run --rm playwright-automation:v1 pytest test_framework_web_api.py --browser_name chromium --url_key Login --headless -v -n 5 --reruns 2
```

**Docker browser note:** Use `--browser_name chromium` in this Linux
container to launch Playwright's bundled Chromium. The `chrome` option
in this project's `conftest.py` requests branded Google Chrome
(`channel="chrome"`), which is not installed in the base image by
default. Use `--headless` because a standard container does not have a
graphical display/X server.

## 7. Run tests and preserve Allure results on Windows

This is the full command used for the successful Docker test run:

``` powershell
docker run --rm `
  -v "${PWD}\allure-results:/app/allure-results" `
  playwright-automation:v1 `
  pytest test_framework_web_api.py --browser_name chromium --url_key Login --headless -v -n 5 --reruns 2 --alluredir=allure-results
```

Explanation:

  -----------------------------------------------------------------------
  Option                              Explanation
  ----------------------------------- -----------------------------------
  `docker run`                        Creates and starts a container

  `--rm`                              Removes the container after it
                                      exits

  `-v`                                Mounts a Windows folder into the
                                      container

  `${PWD}\allure-results`             Allure results folder in the
                                      current Windows project directory

  `/app/allure-results`               Corresponding folder inside the
                                      container

  `playwright-automation:v1`          Image used to create the container

  `--browser_name chromium`           Uses Playwright's bundled Chromium

  `--url_key Login`                   Selects the `Login` URL
                                      configuration from the project

  `--headless`                        Runs without a graphical display

  `-n 5`                              Uses five pytest-xdist workers

  `--reruns 2`                        Retries failed tests up to two
                                      times

  `--alluredir=allure-results`        Writes Allure result files to the
                                      mounted directory
  -----------------------------------------------------------------------

The volume mount is important: files written to `/app/allure-results`
are saved in the Windows project folder and remain available after the
container is removed.

### Verify Allure results on Windows

``` powershell
Get-ChildItem .\allure-results
```

## 8. Other useful Docker commands

  ---------------------------------------------------------------------------
  Command                                 Purpose
  --------------------------------------- -----------------------------------
  `docker ps`                             Show running containers

  `docker ps -a`                          Show all containers, including
                                          stopped ones

  `docker stop CONTAINER_ID`              Stop a running container

  `docker rm CONTAINER_ID`                Remove a container

  `docker rmi playwright-automation:v1`   Remove the image

  `docker system df`                      Show Docker disk usage

  `docker logs CONTAINER_ID`              View container logs

  `docker exec -it CONTAINER_ID bash`     Open a Bash shell inside a running
                                          container
  ---------------------------------------------------------------------------

**Caution:** `docker system prune` removes unused Docker resources.
Review what will be removed before confirming the command.

## 9. Repeatable workflow

From PowerShell:

1.  Navigate to the project:

    ``` powershell
    cd D:\Projects\Playwright_API_UI
    ```

2.  Rebuild the image after dependency or project changes:

    ``` powershell
    docker build -t playwright-automation:v1 .
    ```

3.  Run the tests using the Allure-enabled command in section 7.

4.  Review the pytest summary in the terminal.

5.  Confirm that Allure result files were saved:

    ``` powershell
    Get-ChildItem .\allure-results
    ```

## 10. Verified environment and result

The following configuration was used for the successful Docker run:

  Area                               Verified configuration/result
  ---------------------------------- -----------------------------------------------------
  Host operating system              Windows 11
  Container engine                   Docker Desktop, Linux containers
  Base image                         `mcr.microsoft.com/playwright/python:v1.65.2-noble`
  Python in container                3.12
  Playwright                         1.65.2
  Pytest                             9.2.0
  Browser                            Playwright bundled Chromium
  Browser mode                       Headless
  Parallel execution                 5 workers
  Retry setting                      2 reruns
  Reporting                          Allure results persisted to Windows
  Test result                        33 passed
  Execution time                     58.34 seconds
  Warnings after dependency update   0

The Docker image includes the project dependencies from
`requirements.txt`. Keep that file as the source of truth for the
packages needed by this project.

## 11. Planned next step: separate Jenkins job

The next stage is to create a **separate Jenkins job** that runs this
Docker image.

The existing Windows Jenkins job should remain unchanged while Docker
execution is introduced and validated independently.

Target flow:

``` text
Windows 11 development machine
          |
          v
     Docker Desktop
          |
          v
playwright-automation:v1
(Python + pytest + Playwright + Chromium)
          |
          v
  Headless pytest execution
          |
          v
 Allure results on Windows
```

The separate Jenkins job can later build or use the image, execute the
tests, and publish reports without replacing the existing Windows
pipeline.
