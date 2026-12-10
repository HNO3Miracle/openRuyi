# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/jmespath/go-jmespath

%global go_submodules %{expand:
github.com/jmespath/go-jmespath 0.4.0
github.com/jmespath/go-jmespath/internal/testify 1.5.1
}

Name:           go-github-jmespath-go-jmespath
Version:        0.4.0
Release:        %autorelease
Summary:        JMESPath implementation for Go
License:        Apache-2.0
URL:            https://github.com/jmespath/go-jmespath
# Module: github.com/jmespath/go-jmespath@v0.4.0
#!RemoteAsset:  sha256:d1f77b6790d7c4321a74260f3675683d3ac06b0a614b5f83e870beae0a8b2867
Source0:        https://proxy.golang.org/github.com/jmespath/go-jmespath/@v/v0.4.0.zip#/module-0-v0.4.0.zip
# Module: github.com/jmespath/go-jmespath/internal/testify@v1.5.1
#!RemoteAsset:  sha256:338f73832eb2a63ab0c912197e653c7b62426fc4387e0a76ab0d43c65e29b3e1
Source1:        https://proxy.golang.org/github.com/jmespath/go-jmespath/internal/testify/@v/v1.5.1.zip#/module-1-v1.5.1.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/davecgh/go-spew/spew)
BuildRequires:  go(github.com/pmezard/go-difflib/difflib)
BuildRequires:  go(github.com/stretchr/objx)
BuildRequires:  go(gopkg.in/yaml.v2)
Requires:       go(github.com/davecgh/go-spew/spew)
Requires:       go(github.com/pmezard/go-difflib/difflib)
Requires:       go(github.com/stretchr/objx)
Requires:       go(gopkg.in/yaml.v2)

%description
This package provides JMESPath implementation for Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/jmespath/go-jmespath"
cp -a "module-0/github.com/jmespath/go-jmespath@v0.4.0/." "gopath/src/github.com/jmespath/go-jmespath/"
install -D -p -m 0644 "module-0/github.com/jmespath/go-jmespath@v0.4.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/jmespath/go-jmespath/internal/testify"
cp -a "module-1/github.com/jmespath/go-jmespath/internal/testify@v1.5.1/." "gopath/src/github.com/jmespath/go-jmespath/internal/testify/"
install -D -p -m 0644 "module-1/github.com/jmespath/go-jmespath/internal/testify@v1.5.1/LICENSE" "licenses/module-1/LICENSE"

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
# The bundled internal/testify copy is a test helper. Its own assert/mock/suite
# self-tests fail under newer Go vet and intentional panic subtests, while the
# jmespath package tests are still run. - HNO3Miracle
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/jmespath/go-jmespath/internal/testify/assert.*|github\.com/jmespath/go-jmespath/internal/testify/mock|github\.com/jmespath/go-jmespath/internal/testify/suite')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
