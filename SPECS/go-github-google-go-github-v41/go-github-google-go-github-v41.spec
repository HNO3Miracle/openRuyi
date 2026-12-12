# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/google/go-github

%global go_submodules %{expand:
github.com/google/go-github/v41 41.0.0
}

Name:           go-github-google-go-github-v41
Version:        41.0.0
Release:        %autorelease
Summary:        Go client library for the GitHub API
License:        BSD-3-Clause
URL:            https://github.com/google/go-github
# Module: github.com/google/go-github/v41@v41.0.0
#!RemoteAsset:  sha256:1b82d46294b48fef4fcf2ea116388685b42b7d90d5e9686e355820c78381bb5b
Source0:        https://proxy.golang.org/github.com/google/go-github/v41/@v/v41.0.0.zip#/module-0-v41.0.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/google/go-github/pull/4029
Patch1000:      1000-feat-Ensure-compatibility-with-encoding-json-v2-experiment.patch

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-querystring/query)
BuildRequires:  go(golang.org/x/crypto/openpgp)
BuildRequires:  go(golang.org/x/crypto/ssh/terminal)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(google.golang.org/appengine)
BuildRequires:  go(google.golang.org/appengine/log)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(github.com/google/go-github/v41) = 41.0.0

Requires:       go(github.com/google/go-querystring/query)
Requires:       go(golang.org/x/crypto/openpgp)

%description
Go-github provides a Go client library for accessing the GitHub REST API.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/google/go-github/v41"
cp -a "module-0/github.com/google/go-github/v41@v41.0.0/." "gopath/src/github.com/google/go-github/v41/"
install -D -p -m 0644 "module-0/github.com/google/go-github/v41@v41.0.0/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/github.com/google/go-github/v41" < "%{PATCH1000}"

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
%{__go} test %{go_test_flags_default} "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
