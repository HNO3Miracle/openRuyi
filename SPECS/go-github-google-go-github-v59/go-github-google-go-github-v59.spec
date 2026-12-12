# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/google/go-github/v59

%global go_submodules %{expand:
github.com/google/go-github/v59 59.0.0
}

Name:           go-github-google-go-github-v59
Version:        59.0.0
Release:        %autorelease
Summary:        Go client library for the GitHub API
License:        BSD-3-Clause
URL:            https://github.com/google/go-github
# Module: github.com/google/go-github/v59@v59.0.0
#!RemoteAsset:  sha256:37f0fc5c5487cf97eba600a2ba70d52e1c1acf6da62c67204614a4386c262399
Source0:        https://proxy.golang.org/github.com/google/go-github/v59/@v/v59.0.0.zip#/module-0-v59.0.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Some build environments map .txt to the generic application/octet-stream MIME
# type; sniff named assets before falling back to the default upload type.
# - HNO3Miracle
Patch2000:      2000-detect-generic-release-asset-content-types.patch
# https://github.com/google/go-github/pull/4029 backport
Patch2001:      2001-Ensure-compatibility-with-encoding-json-v2-experimen.patch

BuildRequires:  go >= 1.17
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-querystring/query)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(github.com/google/go-github/v59) = 59.0.0

Requires:       go(github.com/google/go-querystring/query)

%description
go-github is a Go client library for accessing the GitHub REST API.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/google/go-github/v59"
cp -a "module-0/github.com/google/go-github/v59@v59.0.0/." "gopath/src/github.com/google/go-github/v59/"
install -D -p -m 0644 "module-0/github.com/google/go-github/v59@v59.0.0/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/github.com/google/go-github/v59" < "%{PATCH2000}"
patch -p1 -d "gopath/src/github.com/google/go-github/v59" < "%{PATCH2001}"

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
# Go 1.26 vet reports Errorf %q with a *strings.Reader argument in upstream
# github tests; keep tests enabled but disable vet. - HNO3Miracle
%{__go} test %{go_test_flags_default} -vet=off $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/google/go-github/v59/example.*|github\.com/google/go-github/v59/scrape.*|github\.com/google/go-github/v59/tools.*|github\.com/google/go-github/example.*/v59|github\.com/google/go-github/scrape.*/v59|github\.com/google/go-github/tools.*/v59')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
