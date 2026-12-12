# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/evanphx/json-patch

%global go_submodules %{expand:
github.com/evanphx/json-patch 5.9.11
github.com/evanphx/json-patch/v5 5.9.11
}

Name:           go-github-evanphx-json-patch
Version:        5.9.11
Release:        %autorelease
Summary:        JSON Patch and JSON Merge Patch library for Go
License:        BSD-3-Clause
URL:            https://github.com/evanphx/json-patch
# Module: github.com/evanphx/json-patch/v5@v5.9.11
#!RemoteAsset:  sha256:3f0d0d6f000bafd2c65d2e7a10b14ea0c6cb999ed3712e30758648dacc9d1ba0
Source0:        https://proxy.golang.org/github.com/evanphx/json-patch/v5/@v/v5.9.11.zip#/module-0-v5.9.11.zip
# Module: github.com/evanphx/json-patch@v5.9.11+incompatible
#!RemoteAsset:  sha256:af5cea0ba018fd82ff0ec91b4f96aeabace8bea174e74af389554936fc605a4e
Source1:        https://proxy.golang.org/github.com/evanphx/json-patch/@v/v5.9.11+incompatible.zip#/module-1-v5.9.11+incompatible.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.18
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/jessevdk/go-flags)

%description
This package provides implementations of JSON Patch and JSON Merge Patch. It
includes both the original import path and the v5 module from the same source
repository.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/evanphx/json-patch/v5"
cp -a "module-0/github.com/evanphx/json-patch/v5@v5.9.11/." "gopath/src/github.com/evanphx/json-patch/v5/"
install -D -p -m 0644 "module-0/github.com/evanphx/json-patch/v5@v5.9.11/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/evanphx/json-patch"
cp -a "module-1/github.com/evanphx/json-patch@v5.9.11+incompatible/." "gopath/src/github.com/evanphx/json-patch/"
install -D -p -m 0644 "module-1/github.com/evanphx/json-patch@v5.9.11+incompatible/LICENSE" "licenses/module-1/LICENSE"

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
# Go 1.27 vet rejects some test code; keep the tests enabled with vet disabled.
%{__go} test %{go_test_flags_default} -vet=off "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
