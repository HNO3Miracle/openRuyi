# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/golang/mock

%global go_submodules %{expand:
github.com/golang/mock 1.6.0
}

Name:           go-github-golang-mock
Version:        1.6.0
Release:        %autorelease
Summary:        Mocking framework and generator for Go
License:        Apache-2.0
URL:            https://github.com/golang/mock
# Module: github.com/golang/mock@v1.6.0
#!RemoteAsset:  sha256:fa25916b546f90da49418f436e3a61e4c5dae898cf3c82b0007b5a6fab74261b
Source0:        https://proxy.golang.org/github.com/golang/mock/@v/v1.6.0.zip#/module-0-v1.6.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

Patch2000:      2000-mockgen-restore-environment-after-GOPATH-tests.patch

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(golang.org/x/mod/modfile)
BuildRequires:  go(golang.org/x/tools/imports)
BuildRequires:  go(golang.org/x/tools/present)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(github.com/golang/mock) = 1.6.0

Requires:       go(golang.org/x/tools/present)

%description
GoMock provides controller and matcher libraries together with the mockgen
source and reflection-based mock generator.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/golang/mock"
cp -a "module-0/github.com/golang/mock@v1.6.0/." "gopath/src/github.com/golang/mock/"
install -D -p -m 0644 "module-0/github.com/golang/mock@v1.6.0/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/github.com/golang/mock" < "%{PATCH2000}"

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
