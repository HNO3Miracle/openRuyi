# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           iris
%define go_import_path  github.com/kataras/iris/v12

Name:           go-github-kataras-iris-v12
Version:        12.2.12
Release:        %autorelease
Summary:        Implements the highest realistic performance, easy to learn Go web framework
License:        BSD-3-Clause
URL:            https://github.com/kataras/iris
#!RemoteAsset:  sha256:53770deb40bac4eafeaea22be857c31b13eacb8deca786eee636b208cfd00148
Source0:        https://github.com/kataras/iris/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# golog 0.1.15 replaced pio with its own printer package.
Patch0:         0001-use-golog-printer-for-rich-output.patch

# TestEmailEvaluatorRaw expects the pre-Go 1.27 net/mail behaviour.
BuildOption(check):  -vet=off -skip ^TestEmailEvaluatorRaw$

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/BurntSushi/toml)
BuildRequires:  go(github.com/CloudyKit/jet/v6)
BuildRequires:  go(github.com/Joker/jade)
BuildRequires:  go(github.com/Shopify/goreferrer)
BuildRequires:  go(github.com/andybalholm/brotli)
BuildRequires:  go(github.com/blang/semver/v4)
BuildRequires:  go(github.com/dgraph-io/badger/v4)
BuildRequires:  go(github.com/fatih/structs)
BuildRequires:  go(github.com/flosch/pongo2/v4)
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/gomarkdown/markdown)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/securecookie)
BuildRequires:  go(github.com/iris-contrib/httpexpect/v2)
BuildRequires:  go(github.com/iris-contrib/schema)
BuildRequires:  go(github.com/json-iterator/go)
BuildRequires:  go(github.com/kataras/blocks)
BuildRequires:  go(github.com/kataras/golog)
BuildRequires:  go(github.com/kataras/jwt)
BuildRequires:  go(github.com/kataras/neffos)
BuildRequires:  go(github.com/kataras/pio)
BuildRequires:  go(github.com/kataras/sitemap)
BuildRequires:  go(github.com/kataras/tunnel)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/mailgun/raymond/v2)
BuildRequires:  go(github.com/mailru/easyjson)
BuildRequires:  go(github.com/josharian/intern)
BuildRequires:  go(github.com/CloudyKit/fastprinter)
BuildRequires:  go(github.com/microcosm-cc/bluemonday)
BuildRequires:  go(github.com/redis/go-redis/v9)
BuildRequires:  go(github.com/schollz/closestmatch)
BuildRequires:  go(github.com/shirou/gopsutil/v3)
BuildRequires:  go(github.com/tdewolff/minify/v2)
BuildRequires:  go(github.com/vmihailenco/msgpack/v5)
BuildRequires:  go(github.com/yosssi/ace)
BuildRequires:  go(go.etcd.io/bbolt)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/protobuf/encoding)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(gopkg.in/ini.v1)
BuildRequires:  go(gopkg.in/yaml.v3)

Requires:       go(github.com/BurntSushi/toml)
Requires:       go(github.com/CloudyKit/jet/v6)
Requires:       go(github.com/Joker/jade)
Requires:       go(github.com/Shopify/goreferrer)
Requires:       go(github.com/andybalholm/brotli)
Requires:       go(github.com/blang/semver/v4)
Requires:       go(github.com/dgraph-io/badger/v4)
Requires:       go(github.com/fatih/structs)
Requires:       go(github.com/flosch/pongo2/v4)
Requires:       go(github.com/golang/snappy)
Requires:       go(github.com/gomarkdown/markdown)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/securecookie)
Requires:       go(github.com/iris-contrib/httpexpect/v2)
Requires:       go(github.com/iris-contrib/schema)
Requires:       go(github.com/json-iterator/go)
Requires:       go(github.com/kataras/blocks)
Requires:       go(github.com/kataras/golog)
Requires:       go(github.com/kataras/jwt)
Requires:       go(github.com/kataras/neffos)
Requires:       go(github.com/kataras/pio)
Requires:       go(github.com/kataras/sitemap)
Requires:       go(github.com/kataras/tunnel)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/mailgun/raymond/v2)
Requires:       go(github.com/mailru/easyjson)
Requires:       go(github.com/josharian/intern)
Requires:       go(github.com/CloudyKit/fastprinter)
Requires:       go(github.com/microcosm-cc/bluemonday)
Requires:       go(github.com/redis/go-redis/v9)
Requires:       go(github.com/schollz/closestmatch)
Requires:       go(github.com/shirou/gopsutil/v3)
Requires:       go(github.com/tdewolff/minify/v2)
Requires:       go(github.com/vmihailenco/msgpack/v5)
Requires:       go(github.com/yosssi/ace)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/protobuf/encoding)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(gopkg.in/ini.v1)
Requires:       go(gopkg.in/yaml.v3)

%description
News
 | 🚀 **Iris v14 is on the way.** The next major version is the largest
 | release in the project's history: the framework rebuilt on Go
generics,
 | an application builder the compiler checks, request helpers that
 | validate for you, one central error map, thirty built-in middleware
and
 | a book that ships inside the repository. See what is coming in Iris
v14
 | below.
 |
 | The version you are reading about here, **v12**, keeps working and
 | keeps getting fixes. v14 arrives on a new import path, so nothing on
 | your side breaks the day it lands.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
