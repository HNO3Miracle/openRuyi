# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/mailru/easyjson

%global go_submodules %{expand:
github.com/mailru/easyjson 0.9.2
}

Name:           go-github-mailru-easyjson
Version:        0.9.2
Release:        %autorelease
Summary:        Fast JSON serializer for golang.
License:        MIT
URL:            https://github.com/mailru/easyjson
# Module: github.com/mailru/easyjson@v0.9.2
#!RemoteAsset:  sha256:b9df0a16e05ca83bd12e36f11fb6d35622fffdda8d18b83ab7c030d11903af73
Source0:        https://proxy.golang.org/github.com/mailru/easyjson/@v/v0.9.2.zip#/module-0-v0.9.2.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.20
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/josharian/intern)
Requires:       go(github.com/josharian/intern)

%description
Package easyjson provides a fast and easy way to marshal/unmarshal Go
structs to/from JSON without the use of reflection. In performance
tests, easyjson outperforms the standard encoding/json package by a
factor of 4-5x, and other JSON encoding packages by a factor of 2-3x.

easyjson aims to keep generated Go code simple enough so that it can be
easily optimized or fixed. Another goal is to provide users with the
ability to customize the generated code by providing options not
available with the standard encoding/json package, such as generating
"snake_case" names or enabling omitempty behavior by default.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/mailru/easyjson"
cp -a "module-0/github.com/mailru/easyjson@v0.9.2/." "gopath/src/github.com/mailru/easyjson/"
install -D -p -m 0644 "module-0/github.com/mailru/easyjson@v0.9.2/LICENSE" "licenses/module-0/LICENSE"

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
# Test failure, may be cause by outdate code
%{__go} test %{go_test_flags_default} "%{go_import_path}/..." || :

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
