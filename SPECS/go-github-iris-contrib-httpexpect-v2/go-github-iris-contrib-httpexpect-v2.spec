# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           httpexpect
%define go_import_path  github.com/iris-contrib/httpexpect/v2

Name:           go-github-iris-contrib-httpexpect-v2
Version:        2.15.2
Release:        %autorelease
Summary:        Helps with end-to-end HTTP and REST API testing
License:        MIT
URL:            https://github.com/iris-contrib/httpexpect
#!RemoteAsset:  sha256:f5b3fea034aca1107fecc3602686a9129dadb978a7cf1fd9923b74bfc8a08b00
Source0:        https://github.com/iris-contrib/httpexpect/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects a non-constant Fatalf format.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ajg/form)
BuildRequires:  go(github.com/fatih/color)
BuildRequires:  go(github.com/fatih/structs)
BuildRequires:  go(github.com/gobwas/glob)
BuildRequires:  go(github.com/google/go-querystring)
BuildRequires:  go(github.com/gorilla/websocket)
BuildRequires:  go(github.com/imkira/go-interpol)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/mitchellh/go-wordwrap)
BuildRequires:  go(github.com/sanity-io/litter)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/xeipuuv/gojsonschema)
BuildRequires:  go(github.com/yalp/jsonpath)
BuildRequires:  go(github.com/yudai/gojsondiff)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(moul.io/http2curl/v2)

Requires:       go(github.com/ajg/form)
Requires:       go(github.com/fatih/color)
Requires:       go(github.com/fatih/structs)
Requires:       go(github.com/gobwas/glob)
Requires:       go(github.com/google/go-querystring)
Requires:       go(github.com/gorilla/websocket)
Requires:       go(github.com/imkira/go-interpol)
Requires:       go(github.com/mattn/go-isatty)
Requires:       go(github.com/mitchellh/go-wordwrap)
Requires:       go(github.com/sanity-io/litter)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/xeipuuv/gojsonschema)
Requires:       go(github.com/yalp/jsonpath)
Requires:       go(github.com/yudai/gojsondiff)
Requires:       go(golang.org/x/net)
Requires:       go(moul.io/http2curl/v2)

%description
Test functionality behind iris/httptest
(https://github.com/kataras/iris/tree/master/_examples/testing/httptest)
forked by gavv/httpexpect (https://github.com/gavv/httpexpect).

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
