# np-home-selling

## Installing the Prerequisites

### Installing Python on Windows

Please see [How to Install Python on Windows | DigitalOcean](https://www.digitalocean.com/community/tutorials/install-python-windows-10).

### Installing PIP on Windows

Please see [How to Install PIP on Windows - GeeksforGeeks](https://www.geeksforgeeks.org/installation-guide/how-to-install-pip-on-windows/)

### Activating the Python Virtual Environment on Windows

In the project root, run this command at the command line:

```shell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\bin\Activate.ps1
```

There is more information at [Python VENV Virtual Environment Tutorial on Windows for Absolute Beginners : 7 Steps - Instructables](https://www.instructables.com/Python-VENV-Virtual-Environment-Tutorial-on-Window/) and [venv — Creation of virtual environments — Python 3.14.2 documentation](https://docs.python.org/3/library/venv.html).

### Installing the Project's Dependencies Using PIP

In the project root, run this script at the command line:

```shell
pip install -r requirements.txt
```

## Running the Pelican Site Generator

In the project root, run this command at the command line:

```shell
pelican -r -l
```

The homepage and documentation of Pelican can be found at [Pelican – A Python Static Site Generator](https://getpelican.com/).

## Modifying the Site Content

Change into `content/pages` and edit the Markdown files there. 

Please see this guides for an introduction to Markdown:

* [Getting Started | Markdown Guide](https://www.markdownguide.org/getting-started/)
* [Basic Syntax | Markdown Guide](https://www.markdownguide.org/basic-syntax/)
* [Extended Syntax | Markdown Guide](https://www.markdownguide.org/extended-syntax/)

## Modifying the Gallery Images

Change into `content/images/gallery` and edit the images there.
