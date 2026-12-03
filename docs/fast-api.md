### Install FastAPI skill with uvx library-skills

Source: https://fastapi.tiangolo.com/tutorial/

Install the official FastAPI skill for your installed version from your project directory.

```bash
uvx library-skills
```

--------------------------------

### Make a GET request with Requests

Source: https://fastapi.tiangolo.com/alternatives/

Example of a GET request using the Requests library, showing its simple and intuitive API.

```python
response = requests.get("http://example.com/some/url")
```

--------------------------------

### Install FastAPI and run fastapi dev main.py

Source: https://fastapi.tiangolo.com/release-notes/

Install or upgrade FastAPI and start the development server with the new `fastapi` CLI. The command watches for changes and serves the app at http://127.0.0.1:8000 with API docs at /docs.

```bash
$ pip install --upgrade fastapi

$ fastapi dev main.py


 ╭────────── FastAPI CLI - Development mode ───────────╮
 │                                                     │
 │  Serving at: http://127.0.0.1:8000                  │
 │                                                     │
 │  API docs: http://127.0.0.1:8000/docs               │
 │                                                     │
 │  Running in development mode, for production use:   │
 │                                                     │
 │  fastapi run                                        │
 │                                                     │
 ╰─────────────────────────────────────────────────────╯

INFO:     Will watch for changes in these directories: ['/home/user/code/awesomeapp']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [2248755] using WatchFiles
INFO:     Started server process [2248757]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

--------------------------------

### Install FastAPI with standard dependencies using uv add

Source: https://fastapi.tiangolo.com/

Installs FastAPI with the standard group of optional dependencies. Use this to get the default set of extras including uvicorn, fastapi-cli, and fastapi-cloud-cli.

```shell
uv add "fastapi[standard]"
```

--------------------------------

### Run FastAPI development server with uv run fastapi dev

Source: https://fastapi.tiangolo.com/tutorial/

Run the FastAPI development server with uv run fastapi dev. The output shows the server starting, watching for changes, and running on http://127.0.0.1:8000 with documentation at /docs.

```console
$ <font color="#4E9A06">uv run fastapi</font> dev

  <span style="background-color:#009485"><font color="#D3D7CF"> FastAPI </font></span>  Starting development server 🚀

             Searching for package file structure from directories
             with <font color="#3465A4">__init__.py</font> files
             Importing from <font color="#75507B">/home/user/code/</font><font color="#AD7FA8">awesomeapp</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> module </font></span>  🐍 main.py

     <span style="background-color:#007166"><font color="#D3D7CF"> code </font></span>  Importing the FastAPI app object from the module with
             the following code:

             <u style="text-decoration-style:solid">from </u><u style="text-decoration-style:solid"><b>main</b></u><u style="text-decoration-style:solid"> import </u><u style="text-decoration-style:solid"><b>app</b></u>

      <span style="background-color:#007166"><font color="#D3D7CF"> app </font></span>  Using import string: <font color="#3465A4">main:app</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Server started at <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000</u></font>
   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Documentation at <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000/docs</u></font>

      <span style="background-color:#007166"><font color="#D3D7CF"> tip </font></span>  Running in development mode, for production use:
             <b>fastapi run</b>

             Logs:

     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Will watch for changes in these directories:
             <b>[</b><font color="#4E9A06">&apos;/home/user/code/awesomeapp&apos;</font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Uvicorn running on <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000</u></font> <b>(</b>Press CTRL+C
             to quit<b>)</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started reloader process <b>[</b><font color="#34E2E2"><b>383138</b></font><b>]</b> using WatchFiles
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>383153</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
```

--------------------------------

### Install FastAPI skill with uvx library-skills

Source: https://fastapi.tiangolo.com/python-types/

Run from your project directory to install the official FastAPI skill for your installed version.

```bash
uvx library-skills
```

--------------------------------

### Install FastAPI with uv add "fastapi[standard]"

Source: https://fastapi.tiangolo.com/tutorial/

Run these commands to set up a new FastAPI project with uv. The --bare flag creates only a minimal pyproject.toml, and uv add creates a .venv virtual environment, adds FastAPI to pyproject.toml, and generates uv.lock.

```bash
$ uv init awesome-project --bare
$ cd awesome-project
$ uv add "fastapi[standard]"

---> 100%
```

--------------------------------

### Start Traefik with --configFile=traefik.toml

Source: https://fastapi.tiangolo.com/advanced/behind-a-proxy/

Start Traefik with the configuration file traefik.toml. The output confirms the configuration was loaded.

```bash
$ ./traefik --configFile=traefik.toml

INFO[0000] Configuration loaded from file: /home/user/awesomeapi/traefik.toml
```

--------------------------------

### Define a FastAPI GET path operation

Source: https://fastapi.tiangolo.com/alternatives/

FastAPI path operation counterpart to the Requests example, demonstrating similar syntax with @app.get.

```python
@app.get("/some/url")
def read_url():
    return {"message": "Hello World"}
```

--------------------------------

### Install FastAPI skill with uvx library-skills

Source: https://fastapi.tiangolo.com/

Run this command from your project directory to install the official FastAPI skill for your installed version. Use it when setting up AI coding agents.

```bash
uvx library-skills
```

--------------------------------

### Run Uvicorn with import string

Source: https://fastapi.tiangolo.com/deployment/manually/

Run the ASGI server manually by passing an import string in the format `module:object`. The example starts Uvicorn on all IPs at port 80. Avoid using the `--reload` option in production.

```bash
$ uv run uvicorn main:app --host 0.0.0.0 --port 80

<span style="color: green;">INFO</span>:     Uvicorn running on http://0.0.0.0:80 (Press CTRL+C to quit)
```

--------------------------------

### Install FastAPI all extras with uv add

Source: https://fastapi.tiangolo.com/advanced/settings/

pydantic-settings is included when installing the all extras.

```bash
$ uv add "fastapi[all]"
---> 100%
```

--------------------------------

### Install FastAPI with standard dependencies

Source: https://fastapi.tiangolo.com/release-notes/

Use this command to install FastAPI with the standard optional dependencies, including Uvicorn and fastapi-cli. This is now the recommended installation method instead of plain `pip install fastapi`.

```bash
pip install "fastapi[standard]"
```

--------------------------------

### Install FastAPI without standard dependencies using uv add

Source: https://fastapi.tiangolo.com/

Installs FastAPI without the standard optional dependencies. Use this if you want a minimal installation.

```shell
uv add fastapi
```

--------------------------------

### Declare OpenAPI examples with Body and openapi_examples (Annotated)

Source: https://fastapi.tiangolo.com/tutorial/schema-extra-example/

Use the `openapi_examples` parameter with `Body()` to define multiple OpenAPI-specific examples for a request body. Each example is a dict with keys like `summary`, `description`, and `value`. This example uses the `Annotated` style.

```python
from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.put("/items/{item_id}")
async def update_item(
    *,
    item_id: int,
    item: Annotated[
        Item,
        Body(
            openapi_examples={
                "normal": {
                    "summary": "A normal example",
                    "description": "A **normal** item works correctly.",
                    "value": {
                        "name": "Foo",
                        "description": "A very nice Item",
                        "price": 35.4,
                        "tax": 3.2,
                    },
                },
                "converted": {
                    "summary": "An example with converted data",
                    "description": "FastAPI can convert price `strings` to actual `numbers` automatically",
                    "value": {
                        "name": "Bar",
                        "price": "35.4",
                    },
                },
                "invalid": {
                    "summary": "Invalid data is rejected with an error",
                    "value": {
                        "name": "Baz",
                        "price": "thirty five point four",
                    },
                },
            },
        ),
    ],
):
    results = {"item_id": item_id, "item": item}
    return results
```

--------------------------------

### Body with multiple examples (non-Annotated)

Source: https://fastapi.tiangolo.com/tutorial/schema-extra-example/

Pass multiple `examples` to `Body()` to add several examples to the JSON Schema for the request body. This example uses the non-Annotated version.

```python
from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.put("/items/{item_id}")
async def update_item(
    *,
    item_id: int,
    item: Item = Body(
        examples=[
            {
                "name": "Foo",
                "description": "A very nice Item",
                "price": 35.4,
                "tax": 3.2,
            },
            {
                "name": "Bar",
                "price": "35.4",
            },
            {
                "name": "Baz",
                "price": "thirty five point four",
            },
        ],
    ),
):
    results = {"item_id": item_id, "item": item}
    return results
```

--------------------------------

### Body with examples (Annotated)

Source: https://fastapi.tiangolo.com/tutorial/schema-extra-example/

Pass `examples` to `Body()` to add a single example to the JSON Schema for the request body. This example uses the `Annotated` version.

```python
from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.put("/items/{item_id}")
async def update_item(
    item_id: int,
    item: Annotated[
        Item,
        Body(
            examples=[
                {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                }
            ],
        ),
    ],
):
    results = {"item_id": item_id, "item": item}
    return results
```

--------------------------------

### Response for path parameter example

Source: https://fastapi.tiangolo.com/tutorial/path-params/

Running the example and visiting http://127.0.0.1:8000/items/foo returns this JSON response.

```json
{"item_id":"foo"}
```

--------------------------------

### Install FastAPI with standard extras using uv add

Source: https://fastapi.tiangolo.com/advanced/opentelemetry/

Install FastAPI with the standard extras, which include the packages for sending telemetry.

```bash
$ uv add "fastapi[standard]"
---> 100%
```

--------------------------------

### Body with examples (non-Annotated)

Source: https://fastapi.tiangolo.com/tutorial/schema-extra-example/

Pass `examples` to `Body()` to add a single example to the JSON Schema for the request body. This example uses the non-Annotated version.

```python
from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.put("/items/{item_id}")
async def update_item(
    item_id: int,
    item: Item = Body(
        examples=[
            {
                "name": "Foo",
                "description": "A very nice Item",
                "price": 35.4,
                "tax": 3.2,
            }
        ],
    ),
):
    results = {"item_id": item_id, "item": item}
    return results
```

--------------------------------

### Declare OpenAPI examples with Body and openapi_examples (non-Annotated)

Source: https://fastapi.tiangolo.com/tutorial/schema-extra-example/

Use the `openapi_examples` parameter with `Body()` to define multiple OpenAPI-specific examples for a request body. Each example is a dict with keys like `summary`, `description`, and `value`. This example uses the non-Annotated style.

```python
from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.put("/items/{item_id}")
async def update_item(
    *,
    item_id: int,
    item: Item = Body(
        openapi_examples={
            "normal": {
                "summary": "A normal example",
                "description": "A **normal** item works correctly.",
                "value": {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                },
            },
            "converted": {
                "summary": "An example with converted data",
                "description": "FastAPI can convert price `strings` to actual `numbers` automatically",
                "value": {
                    "name": "Bar",
                    "price": "35.4",
                },
            },
            "invalid": {
                "summary": "Invalid data is rejected with an error",
                "value": {
                    "name": "Baz",
                    "price": "thirty five point four",
                },
            },
        },
    ),
):
    results = {"item_id": item_id, "item": item}
    return results
```

--------------------------------

### Body with multiple examples (Annotated)

Source: https://fastapi.tiangolo.com/tutorial/schema-extra-example/

Pass multiple `examples` to `Body()` to add several examples to the JSON Schema for the request body. This example uses the `Annotated` version.

```python
from typing import Annotated

from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.put("/items/{item_id}")
async def update_item(
    *,
    item_id: int,
    item: Annotated[
        Item,
        Body(
            examples=[
                {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                },
                {
                    "name": "Bar",
                    "price": "35.4",
                },
                {
                    "name": "Baz",
                    "price": "thirty five point four",
                },
            ],
        ),
    ],
):
    results = {"item_id": item_id, "item": item}
    return results
```

--------------------------------

### Imports for PNGStreamingResponse example

Source: https://fastapi.tiangolo.com/advanced/stream-data/

Full file preview showing the imports needed for the custom PNGStreamingResponse example.

```python
import base64
from collections.abc import AsyncIterable, Iterable
from io import BytesIO

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
```

--------------------------------

### Example file structure for a bigger FastAPI application

Source: https://fastapi.tiangolo.com/tutorial/bigger-applications/

Example file structure for a larger FastAPI application with multiple modules and subpackages.

```text
.
├── app
│   ├── __init__.py
│   ├── main.py
│   ├── dependencies.py
│   └── routers
│   │   ├── __init__.py
│   │   ├── items.py
│   │   └── users.py
│   └── internal
│       ├── __init__.py
│       └── admin.py
```

--------------------------------

### Install FastAPI skill for Claude Code

Source: https://fastapi.tiangolo.com/ai-development/

For Claude Code, add the --claude flag to also install the skill in .claude/skills.

```bash
uvx library-skills install --skill fastapi --yes --claude
```

--------------------------------

### Example of @lru_cache with arguments

Source: https://fastapi.tiangolo.com/advanced/settings/

Example function decorated with @lru_cache to illustrate caching behavior based on arguments.

```python
@lru_cache
def say_hi(name: str, salutation: str = "Ms."):
    return f"Hello {salutation} {name}"
```

--------------------------------

### Example dict output from .model_dump()

Source: https://fastapi.tiangolo.com/tutorial/extra-models/

Example output of printing the dict from .model_dump().

```python
{
    "username": "john",
    "password": "secret",
    "email": "john.doe@example.com",
    "full_name": None,
}
```

--------------------------------

### Example JSON object with all Item fields

Source: https://fastapi.tiangolo.com/tutorial/body/

Example JSON object matching the Item model with all fields, including optional description and tax.

```json
{
    "name": "Foo",
    "description": "An optional description",
    "price": 45.2,
    "tax": 3.5
}
```

--------------------------------

### Add a GET path operation with @app.get

Source: https://fastapi.tiangolo.com/reference/fastapi/

Use the @app.get decorator to add a path operation for HTTP GET requests. The example registers /items/ and returns a list of items.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/items/")
def read_items():
    return [{"name": "Empanada"}, {"name": "Arepa"}]
```

--------------------------------

### Create a minimal FastAPI app in main.py

Source: https://fastapi.tiangolo.com/tutorial/first-steps/

The simplest FastAPI file. Copy it to a file named main.py.

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}
```

--------------------------------

### Run FastAPI development server with uv run fastapi dev

Source: https://fastapi.tiangolo.com/tutorial/first-steps/

Run the live development server. The output shows the URL where your app is served locally.

```bash
$ uv run fastapi dev

  FastAPI   Starting development server 🚀

             Searching for package file structure from directories
             with __init__.py files
             Importing from /home/user/code/awesomeapp

   module   🐍 main.py

     code   Importing the FastAPI app object from the module with
             the following code:

             from main import app

      app   Using import string: main:app

   server   Server started at http://127.0.0.1:8000
   server   Documentation at http://127.0.0.1:8000/docs

      tip   Running in development mode, for production use:
             fastapi run

             Logs:

     INFO   Will watch for changes in these directories:
             ['/home/user/code/awesomeapp']
     INFO   Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C
             to quit)
     INFO   Started reloader process [383138] using WatchFiles
     INFO   Started server process [383153]
     INFO   Waiting for application startup.
     INFO   Application startup complete.
```

--------------------------------

### Response with root_path /api/v1

Source: https://fastapi.tiangolo.com/advanced/behind-a-proxy/

Example response from the app when started with --root-path /api/v1, showing the root_path value in the JSON output.

```json
{
    "message": "Hello World",
    "root_path": "/api/v1"
}
```

--------------------------------

### Project structure with dist directory

Source: https://fastapi.tiangolo.com/tutorial/frontend/

Example project structure after building the frontend, with the generated files in a dist directory.

```text
.
├── pyproject.toml
├── app
│   ├── __init__.py
│   └── main.py
└── dist
    ├── index.html
    └── assets
        └── app.js
```

--------------------------------

### Example output of served redoc.standalone.js

Source: https://fastapi.tiangolo.com/how-to/custom-docs-ui-assets/

Example beginning of the ReDoc JavaScript file served from the static directory. Use this to verify that static files are served correctly.

```javascript
/*! For license information please see redoc.standalone.js.LICENSE.txt */
!function(e,t){"object"==typeof exports&&"object"==typeof module?module.exports=t(require("null")):
...

```

--------------------------------

### OpenAPI schema with custom extension

Source: https://fastapi.tiangolo.com/advanced/path-operation-advanced-configuration/

Example OpenAPI schema showing the custom extension x-aperture-labs-portal added to the /items/ GET operation. This is the output generated when using openapi_extra.

```json
{
    "openapi": "3.1.0",
    "info": {
        "title": "FastAPI",
        "version": "0.1.0"
    },
    "paths": {
        "/items/": {
            "get": {
                "summary": "Read Items",
                "operationId": "read_items_items__get",
                "responses": {
                    "200": {
                        "description": "Successful Response",
                        "content": {
                            "application/json": {
                                "schema": {}
                            }
                        }
                    }
                },
                "x-aperture-labs-portal": "blue"
            }
        }
    }
}
```

--------------------------------

### Create APIRouter and include it in FastAPI app

Source: https://fastapi.tiangolo.com/reference/apirouter/

Use APIRouter to define path operations and then include the router in the main FastAPI application. The example shows a GET endpoint returning a list of items.

```python
from fastapi import APIRouter, FastAPI

app = FastAPI()
router = APIRouter()

@router.get("/items/")
def read_items():
    return [{"name": "Empanada"}, {"name": "Arepa"}]

app.include_router(router)
```

--------------------------------

### Import app from app.main

Source: https://fastapi.tiangolo.com/tutorial/bigger-applications/

Equivalent import statement for the entrypoint configuration app.main:app.

```python
from app.main import app
```

--------------------------------

### GET /items/

Source: https://fastapi.tiangolo.com/tutorial/header-params/

Defines a path operation that reads a header parameter. The header parameter is declared using the `Header` class, which automatically converts underscores to hyphens and treats header names case-insensitively. This example reads the `User-Agent` header.

```APIDOC
## GET /items/

### Description
Reads the `User-Agent` header from the request. The header parameter is declared using `Header`, which automatically converts underscores to hyphens and treats header names case-insensitively.

### Method
GET

### Endpoint
/items/

### Parameters
#### Header Parameters
- **user_agent** (str | None) - Optional - The `User-Agent` header value. Declared with `Header()`.

### Response
#### Success Response (200)
- **User-Agent** (str | None) - The value of the `User-Agent` header.

### Request Example
```
GET /items/
User-Agent: Mozilla/5.0
```

### Response Example
```json
{
    "User-Agent": "Mozilla/5.0"
}
```
```

--------------------------------

### Install Uvicorn with standard extras using uv add

Source: https://fastapi.tiangolo.com/deployment/manually/

Installs Uvicorn with the standard extra dependencies, including uvloop for improved concurrency performance. Use this command to manually add an ASGI server to your project.

```bash
$ uv add "uvicorn[standard]"

---> 100%
```

--------------------------------

### Configure entrypoint for backend package structure

Source: https://fastapi.tiangolo.com/tutorial/first-steps/

For a project structured with a backend package, set the entrypoint to backend.main:app. This is equivalent to importing app from backend.main.

```text
.
├── backend
│   ├── main.py
│   ├── __init__.py
```

```toml
[tool.fastapi]
entrypoint = "backend.main:app"
```

```python
from backend.main import app
```

--------------------------------

### Cannot redefine a path operation: first matching route wins

Source: https://fastapi.tiangolo.com/tutorial/path-params/

Defining the same path twice is not allowed; the first matching path operation is always used. In this example, GET /users returns ["Rick", "Morty"] because it is declared first.

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/users")
async def read_users():
    return ["Rick", "Morty"]


@app.get("/users")
async def read_users2():
    return ["Bean", "Elfo"]
```

--------------------------------

### Use OAuth2PasswordRequestForm to get username and password

Source: https://fastapi.tiangolo.com/tutorial/security/simple-oauth2/

Use OAuth2PasswordRequestForm as a dependency in the /token path operation to receive username and password from form data. The example includes a fake user database and fake password hashing for demonstration; it is not secure and should be replaced with real authentication.

```python
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

fake_users_db = {
    "johndoe": {
        "username": "johndoe",
        "full_name": "John Doe",
        "email": "johndoe@example.com",
        "hashed_password": "fakehashedsecret",
        "disabled": False,
    },
    "alice": {
        "username": "alice",
        "full_name": "Alice Wonderson",
        "email": "alice@example.com",
        "hashed_password": "fakehashedsecret2",
        "disabled": True,
    },
}

app = FastAPI()


def fake_hash_password(password: str):
    return "fakehashed" + password


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None


class UserInDB(User):
    hashed_password: str


def get_user(db, username: str):
    if username in db:
        user_dict = db[username]
        return UserInDB(**user_dict)


def fake_decode_token(token):
    # This doesn't provide any security at all
    # Check the next version
    user = get_user(fake_users_db, token)
    return user


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    user = fake_decode_token(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)],
):
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


@app.post("/token")
async def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user_dict = fake_users_db.get(form_data.username)
    if not user_dict:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    user = UserInDB(**user_dict)
    hashed_password = fake_hash_password(form_data.password)
    if not hashed_password == user.hashed_password:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    return {"access_token": user.username, "token_type": "bearer"}


@app.get("/users/me")
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    return current_user
```

--------------------------------

### Create a `.env` file with environment variables

Source: https://fastapi.tiangolo.com/advanced/settings/

Example `.env` file containing environment variables for the application. Use this to store settings that change across environments.

```bash
ADMIN_EMAIL="deadpool@example.com"
APP_NAME="ChimichangApp"
```

--------------------------------

### Run FastAPI with multiple workers using fastapi run --workers 4

Source: https://fastapi.tiangolo.com/deployment/server-workers/

Run the FastAPI CLI with the --workers flag to start multiple worker processes. The example shows the command and its output, including the parent process and four server processes.

```bash
$ <font color="#4E9A06">fastapi</font> run --workers 4 <u style="text-decoration-style:solid">main.py</u>

  <span style="background-color:#009485"><font color="#D3D7CF"> FastAPI </font></span>  Starting production server 🚀

             Searching for package file structure from directories with
             <font color="#3465A4">__init__.py</font> files
             Importing from <font color="#75507B">/home/user/code/</font><font color="#AD7FA8">awesomeapp</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> module </font></span>  🐍 main.py

     <span style="background-color:#007166"><font color="#D3D7CF"> code </font></span>  Importing the FastAPI app object from the module with the
             following code:

             <u style="text-decoration-style:solid">from </u><u style="text-decoration-style:solid"><b>main</b></u><u style="text-decoration-style:solid"> import </u><u style="text-decoration-style:solid"><b>app</b></u>

      <span style="background-color:#007166"><font color="#D3D7CF"> app </font></span>  Using import string: <font color="#3465A4">main:app</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Server started at <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000</u></font>
   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Documentation at <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000/docs</u></font>

             Logs:

     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Uvicorn running on <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000</u></font> <b>(</b>Press CTRL+C to
             quit<b>)</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started parent process <b>[</b><font color="#34E2E2"><b>27365</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>27368</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>27369</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>27370</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>27367</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
```

--------------------------------

### Install FastAPI with uv

Source: https://fastapi.tiangolo.com/

Add FastAPI with standard dependencies to your project using uv. Ensure the package name is quoted to work in all terminals.

```bash
$ uv add "fastapi[standard]"

---> 100%
```

--------------------------------

### Run Uvicorn with multiple workers using uv run uvicorn --workers 4

Source: https://fastapi.tiangolo.com/deployment/server-workers/

Use the uvicorn command directly with --workers to start multiple worker processes. The example shows the command and its output, including the parent process and four server processes.

```bash
$ uv run uvicorn main:app --host 0.0.0.0 --port 8080 --workers 4
<font color="#A6E22E">INFO</font>:     Uvicorn running on <b>http://0.0.0.0:8080</b> (Press CTRL+C to quit)
<font color="#A6E22E">INFO</font>:     Started parent process [<font color="#A1EFE4"><b>27365</b></font>]
<font color="#A6E22E">INFO</font>:     Started server process [<font color="#A1EFE4">27368</font>]
<font color="#A6E22E">INFO</font>:     Waiting for application startup.
<font color="#A6E22E">INFO</font>:     Application startup complete.
<font color="#A6E22E">INFO</font>:     Started server process [<font color="#A1EFE4">27369</font>]
<font color="#A6E22E">INFO</font>:     Waiting for application startup.
<font color="#A6E22E">INFO</font>:     Application startup complete.
<font color="#A6E22E">INFO</font>:     Started server process [<font color="#A1EFE4">27370</font>]
<font color="#A6E22E">INFO</font>:     Waiting for application startup.
<font color="#A6E22E">INFO</font>:     Application startup complete.
<font color="#A6E22E">INFO</font>:     Started server process [<font color="#A1EFE4">27367</font>]
<font color="#A6E22E">INFO</font>:     Waiting for application startup.
<font color="#A6E22E">INFO</font>:     Application startup complete.
```

--------------------------------

### Project structure with backend package

Source: https://fastapi.tiangolo.com/fastapi-cli/

Example project structure with a backend package containing main.py.

```text
.
├── backend
│   ├── main.py
│   ├── __init__.py
```

--------------------------------

### Run FastAPI development server with uv run fastapi dev

Source: https://fastapi.tiangolo.com/tutorial/security/first-steps/

Run the FastAPI application in development mode. The server starts on http://127.0.0.1:8000.

```bash
$ uv run fastapi dev

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

--------------------------------

### Build frontend with npm run build

Source: https://fastapi.tiangolo.com/tutorial/frontend/

Build a frontend app, generating a directory like ./dist/ with the frontend files.

```bash
npm run build
```

--------------------------------

### Configure OTLP environment variables for FastAPI OpenTelemetry

Source: https://fastapi.tiangolo.com/advanced/opentelemetry/

Set these environment variables to send telemetry to another monitoring service via OTLP. Replace the example endpoint URL with your service's HTTP/protobuf base endpoint. FASTAPI_OTEL_AUTO_CONFIGURE=true enables automatic exporter setup, OTEL_SERVICE_NAME identifies your app, and the endpoint is the base URL for receiving data.

```bash
export FASTAPI_OTEL_AUTO_CONFIGURE=true
export OTEL_SERVICE_NAME=my-api
export OTEL_EXPORTER_OTLP_ENDPOINT=https://collector.example.com
```

--------------------------------

### Create Database Tables on Startup with FastAPI and SQLModel

Source: https://fastapi.tiangolo.com/tutorial/sql-databases/

Use this startup event to create database tables when the application starts. For production, consider using a migration script that runs before starting the app.

```python
# Code above omitted 👆

app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Code below omitted 👇
```

--------------------------------

### Declare Field examples in Pydantic models

Source: https://fastapi.tiangolo.com/tutorial/schema-extra-example/

Use `Field()` with Pydantic models to declare additional `examples` for individual fields. These examples are added to the JSON Schema for the model.

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Item(BaseModel):
    name: str = Field(examples=["Foo"])
    description: str | None = Field(default=None, examples=["A very nice Item"])
    price: float = Field(examples=[35.4])
    tax: float | None = Field(default=None, examples=[3.2])


@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    results = {"item_id": item_id, "item": item}
    return results
```

--------------------------------

### Import app from main module

Source: https://fastapi.tiangolo.com/fastapi-cli/

Equivalent import statement for the entrypoint main:app.

```python
from main import app
```

--------------------------------

### Get token as str without Annotated in FastAPI

Source: https://fastapi.tiangolo.com/tutorial/security/get-current-user/

Non-Annotated version of getting the token as a str. Prefer to use the Annotated version if possible.

```python
from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/items/")
async def read_items(token: str = Depends(oauth2_scheme)):
    return {"token": token}
```

--------------------------------

### get

Source: https://fastapi.tiangolo.com/reference/testclient/

Sends a GET request. Parameters are the same as httpx.request.

```APIDOC
## get

### Description
Send a `GET` request.

**Parameters**: See `httpx.request`.

### Method
get

### Parameters
- **url** - Required - The URL to send the request to.
- **params** - Optional - Default: None
- **headers** - Optional - Default: None
- **cookies** - Optional - Default: None
- **auth** - Optional - Default: USE_CLIENT_DEFAULT
- **follow_redirects** - Optional - Default: USE_CLIENT_DEFAULT
- **timeout** - Optional - Default: USE_CLIENT_DEFAULT
- **extensions** - Optional - Default: None

### Response
Returns a Response object.
```

--------------------------------

### Import app from backend.main module

Source: https://fastapi.tiangolo.com/fastapi-cli/

Equivalent import statement for the entrypoint backend.main:app.

```python
from backend.main import app
```

--------------------------------

### Configure entrypoint for backend package

Source: https://fastapi.tiangolo.com/fastapi-cli/

Set the entrypoint to backend.main:app for the backend package structure.

```toml
[tool.fastapi]
entrypoint = "backend.main:app"
```

--------------------------------

### Get current user without Annotated in FastAPI

Source: https://fastapi.tiangolo.com/tutorial/security/get-current-user/

Non-Annotated version of getting the current user with a Pydantic model. Prefer to use the Annotated version if possible.

```python
from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None


def fake_decode_token(token):
    return User(
        username=token + "fakedecoded", email="john@example.com", full_name="John Doe"
    )


async def get_current_user(token: str = Depends(oauth2_scheme)):
    user = fake_decode_token(token)
    return user


@app.get("/users/me")
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user
```

--------------------------------

### Run the FastAPI development server

Source: https://fastapi.tiangolo.com/

Start the development server with auto-reload using uv run fastapi dev. The server runs on http://127.0.0.1:8000 and provides API docs at /docs.

```bash
$ uv run fastapi dev

 ╭────────── FastAPI CLI - Development mode ───────────╮
 │                                                     │
 │  Serving at: http://127.0.0.1:8000                  │
 │                                                     │
 │  API docs: http://127.0.0.1:8000/docs               │
 │                                                     │
 │  Running in development mode, for production use:   │
 │                                                     │
 │  fastapi run                                        │
 │                                                     │
 ╰─────────────────────────────────────────────────────╯

INFO:     Will watch for changes in these directories: ['/home/user/code/awesomeapp']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [2248755] using WatchFiles
INFO:     Started server process [2248757]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

--------------------------------

### get

Source: https://fastapi.tiangolo.com/reference/fastapi/

Add a path operation using an HTTP GET operation.

```APIDOC
## get

### Description
Add a _path operation_ using an HTTP GET operation.

### Method
`app.get(path, *, response_model=Default(None), status_code=None, tags=None, dependencies=None, summary=None, description=None, response_description="Successful Response", responses=None, deprecated=None, operation_id=None, response_model_include=None, response_model_exclude=None, response_model_by_alias=True, response_model_exclude_unset=False, response_model_exclude_defaults=False, response_model_exclude_none=False, include_in_schema=True, response_class=Default(JSONResponse), name=None, callbacks=None, openapi_extra=None, generate_unique_id_function=Default(generate_unique_id), max_body_size=None, form_limits=None)`

### Parameters
- **path** (str) - Required - The URL path to be used for this _path operation_. For example, in `http://example.com/items`, the path is `/items`.

### Example
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/items/")
def read_items():
    return [{"name": "Empanada"}, {"name": "Arepa"}]
```
```

--------------------------------

### Deploy app to FastAPI Cloud with fastapi deploy

Source: https://fastapi.tiangolo.com/tutorial/first-steps/

Deploy your FastAPI app to FastAPI Cloud with a single command. The CLI automatically detects your FastAPI application and deploys it; if not logged in, your browser opens to complete authentication.

```bash
$ uv run fastapi deploy

Deploying to FastAPI Cloud...

✅ Deployment successful!

🐔 Ready the chicken! Your app is ready at https://myapp.fastapicloud.dev
```

--------------------------------

### Initial project file structure

Source: https://fastapi.tiangolo.com/how-to/custom-docs-ui-assets/

Initial project file structure before adding static files for self-hosting docs assets.

```text
.
├── app
│   ├── __init__.py
│   ├── main.py

```

--------------------------------

### include_router() example

Source: https://fastapi.tiangolo.com/reference/fastapi/

Example of including an APIRouter from another module into the FastAPI app using app.include_router.

```python
from fastapi import FastAPI

from .users import users_router

app = FastAPI()

app.include_router(users_router)
```

--------------------------------

### Example broadcast message on client disconnect

Source: https://fastapi.tiangolo.com/advanced/websockets/

This is the message broadcast to all other clients when a client disconnects, as shown in the example.

```text
Client #1596980209979 left the chat
```