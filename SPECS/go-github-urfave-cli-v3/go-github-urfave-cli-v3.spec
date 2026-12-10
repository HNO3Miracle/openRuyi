# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/urfave/cli

%global go_submodules %{expand:
github.com/urfave/cli/v3 3.13.0
}

Name:           go-github-urfave-cli-v3
Version:        3.13.0
Release:        %autorelease
Summary:        Command-line application framework for Go
License:        MIT
URL:            https://github.com/urfave/cli
# Module: github.com/urfave/cli/v3@v3.13.0
#!RemoteAsset:  sha256:90f537d1ef33c7361904ac1828f04ef6a0003d80a3a3c0902f2f0489e6a6c799
Source0:        https://proxy.golang.org/github.com/urfave/cli/v3/@v/v3.13.0.zip#/module-0-v3.13.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.22
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)

%description
Urfave CLI is a minimal framework for building and organizing command-line
applications in Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/urfave/cli/v3"
cp -a "module-0/github.com/urfave/cli/v3@v3.13.0/." "gopath/src/github.com/urfave/cli/v3/"
install -D -p -m 0644 "module-0/github.com/urfave/cli/v3@v3.13.0/LICENSE" "licenses/module-0/LICENSE"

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
# The docs package imports cli-altsrc, which itself requires this module.
# Current Go vet rejects non-constant format strings in command tests; keep
# running the tests with vet disabled.
%{__go} test %{go_test_flags_default} -vet=off $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/urfave/cli/v3/docs|github\.com/urfave/cli/docs/v3')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
