# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/goccy/go-json

%global go_submodules %{expand:
github.com/goccy/go-json 0.10.6
}

Name:           go-github-goccy-go-json
Version:        0.10.6
Release:        %autorelease
Summary:        Fast JSON encoder and decoder for Go
License:        MIT
URL:            https://github.com/goccy/go-json
# Module: github.com/goccy/go-json@v0.10.6
#!RemoteAsset:  sha256:2296e77cc44facf3596ddd7a5866578a8450b59ad1583cbb70bfbfa77fe0dadc
Source0:        https://proxy.golang.org/github.com/goccy/go-json/@v/v0.10.6.zip#/module-0-v0.10.6.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.25 vet rejects non-constant fmt.Errorf format strings in tests.
# - HNO3Miracle
Patch2000:      2000-fix-test-non-constant-fmt-errorf.patch

BuildRequires:  go >= 1.19
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
This package provides a fast JSON encoder and decoder for Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/goccy/go-json"
cp -a "module-0/github.com/goccy/go-json@v0.10.6/." "gopath/src/github.com/goccy/go-json/"
install -D -p -m 0644 "module-0/github.com/goccy/go-json@v0.10.6/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/github.com/goccy/go-json" < "%{PATCH2000}"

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
