# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/rs/cors

%global go_submodules %{expand:
github.com/rs/cors 1.11.1
}

Name:           go-github-rs-cors
Version:        1.11.1
Release:        %autorelease
Summary:        CORS middleware for Go HTTP servers
License:        MIT
URL:            https://github.com/rs/cors
# Module: github.com/rs/cors@v1.11.1
#!RemoteAsset:  sha256:0555d9d0c18079e1d472d83044bf9fb2517626f1027d3d9d527c7a4294978500
Source0:        https://proxy.golang.org/github.com/rs/cors/@v/v1.11.1.zip#/module-0-v1.11.1.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
Cors provides a net/http middleware that implements Cross-Origin Resource
Sharing for Go HTTP servers.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/rs/cors"
cp -a "module-0/github.com/rs/cors@v1.11.1/." "gopath/src/github.com/rs/cors/"
install -D -p -m 0644 "module-0/github.com/rs/cors@v1.11.1/LICENSE" "licenses/module-0/LICENSE"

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
# Example programs integrate with optional third-party web frameworks.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/rs/cors/examples/.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
