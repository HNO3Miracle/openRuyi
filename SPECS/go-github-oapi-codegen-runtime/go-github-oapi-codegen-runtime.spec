# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: tangyihong <yihong.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/oapi-codegen/runtime

%global go_submodules %{expand:
github.com/oapi-codegen/runtime 1.3.1
github.com/oapi-codegen/runtime/strictmiddleware/echo-v5 1.3.1
}

Name:           go-github-oapi-codegen-runtime
Version:        1.3.1
Release:        %autorelease
Summary:        Runtime helpers for oapi-codegen generated Go code
License:        Apache-2.0
URL:            https://github.com/oapi-codegen/runtime
# Module: github.com/oapi-codegen/runtime@v1.3.1
#!RemoteAsset:  sha256:e442a46b0b44fc22013ff8c2ebcbd56e364bbc287d42a4885d5a08e6ab2aaeb9
Source0:        https://proxy.golang.org/github.com/oapi-codegen/runtime/@v/v1.3.1.zip#/module-0-v1.3.1.zip
# Module: github.com/oapi-codegen/runtime/strictmiddleware/echo-v5@v1.3.1
#!RemoteAsset:  sha256:6956d5c1fb18ac312038a09cc396190a249ffaf8106fe7787a2798b7f9c7da4f
Source1:        https://proxy.golang.org/github.com/oapi-codegen/runtime/strictmiddleware/echo-v5/@v/v1.3.1.zip#/module-1-v1.3.1.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/apapsch/go-jsonmerge/v2)
BuildRequires:  go(github.com/gin-gonic/gin)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/kataras/iris/v12)
BuildRequires:  go(github.com/labstack/echo/v4)
BuildRequires:  go(github.com/labstack/echo/v5)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)

Requires:       go(github.com/apapsch/go-jsonmerge/v2)
Requires:       go(github.com/gin-gonic/gin)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/kataras/iris/v12)
Requires:       go(github.com/labstack/echo/v4)
Requires:       go(github.com/labstack/echo/v5)

%description
This package provides runtime helper functions used by Go code generated
by oapi-codegen, including OpenAPI parameter and request handling helpers.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/oapi-codegen/runtime"
cp -a "module-0/github.com/oapi-codegen/runtime@v1.3.1/." "gopath/src/github.com/oapi-codegen/runtime/"
install -D -p -m 0644 "module-0/github.com/oapi-codegen/runtime@v1.3.1/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/oapi-codegen/runtime/strictmiddleware/echo-v5"
cp -a "module-1/github.com/oapi-codegen/runtime/strictmiddleware/echo-v5@v1.3.1/." "gopath/src/github.com/oapi-codegen/runtime/strictmiddleware/echo-v5/"
install -D -p -m 0644 "module-1/github.com/oapi-codegen/runtime/strictmiddleware/echo-v5@v1.3.1/LICENSE" "licenses/module-1/LICENSE"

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
# Optional strict middleware integrations need their web framework stacks.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/oapi-codegen/runtime/strictmiddleware/echo.*|github\.com/oapi-codegen/runtime/strictmiddleware/gin.*|github\.com/oapi-codegen/runtime/strictmiddleware/iris.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
