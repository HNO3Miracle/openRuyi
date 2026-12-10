# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/grbit/go-json

%global go_submodules %{expand:
github.com/grbit/go-json 0.11.0
}

Name:           go-github-grbit-go-json
Version:        0.11.0
Release:        %autorelease
Summary:        Fast JSON encoder and decoder compatible with encoding/json
License:        MIT
URL:            https://github.com/grbit/go-json
# Module: github.com/grbit/go-json@v0.11.0
#!RemoteAsset:  sha256:36095015182ad83e90d3ac47f1b1c6feef20f4f7c1ae2131e11ed588aa47000d
Source0:        https://proxy.golang.org/github.com/grbit/go-json/@v/v0.11.0.zip#/module-0-v0.11.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.19
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
Go-json provides a fast JSON encoder and decoder that is compatible with Go's
standard encoding/json package.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/grbit/go-json"
cp -a "module-0/github.com/grbit/go-json@v0.11.0/." "gopath/src/github.com/grbit/go-json/"
install -D -p -m 0644 "module-0/github.com/grbit/go-json@v0.11.0/LICENSE" "licenses/module-0/LICENSE"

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
# Skip root package tests: Go 1.26 changes encoding/json error and map-key behavior.
# Skip benchmarks: cannot find package github.com/pquerna/ffjson/fflib/v1.
# Go 1.26 vet rejects upstream non-constant and mismatched format strings.
%{__go} test %{go_test_flags_default} -vet=off $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/grbit/go-json|github\.com/grbit/go-json/benchmarks')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
