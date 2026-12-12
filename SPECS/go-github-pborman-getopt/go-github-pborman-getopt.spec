# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/pborman/getopt

%global go_submodules %{expand:
github.com/pborman/getopt 1.1.0
}

Name:           go-github-pborman-getopt
Version:        1.1.0
Release:        %autorelease
Summary:        Getopt-style option parsing for Go
License:        BSD-3-Clause
URL:            https://github.com/pborman/getopt
# Module: github.com/pborman/getopt@v1.1.0
#!RemoteAsset:  sha256:5117f6054730754441809a2604fe00118686fbb2ed59f17274b5a1881d7133bf
Source0:        https://proxy.golang.org/github.com/pborman/getopt/@v/v1.1.0.zip#/module-0-v1.1.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.25 vet rejects non-constant fmt.Fprintf format strings in examples.
# - HNO3Miracle
Patch2000:      2000-fix-non-constant-fprintf-format.patch

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
Package getopt provides traditional getopt-style command-line option
processing for Go programs.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/pborman/getopt"
cp -a "module-0/github.com/pborman/getopt@v1.1.0/." "gopath/src/github.com/pborman/getopt/"
install -D -p -m 0644 "module-0/github.com/pborman/getopt@v1.1.0/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/github.com/pborman/getopt" < "%{PATCH2000}"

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
# Nested Go modules have their own module path/dependencies; skip them in
# %check so the parent package does not try to test unrelated internal tools.
# - HNO3Miracle
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/pborman/getopt/v2.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
