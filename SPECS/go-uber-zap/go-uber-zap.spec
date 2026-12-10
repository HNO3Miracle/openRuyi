# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path go.uber.org/zap

%global go_submodules %{expand:
go.uber.org/zap 1.28.0
go.uber.org/zap/exp 0.3.0
}

Name:           go-uber-zap
Version:        1.28.0
Release:        %autorelease
Summary:        Blazing fast, structured, leveled logging in Go.
License:        MIT
URL:            https://github.com/uber-go/zap
# Module: go.uber.org/zap@v1.28.0
#!RemoteAsset:  sha256:49d6287497537480c2e9330e3dee9c38ac793fbf9fd2257dbc4fa5697818919c
Source0:        https://proxy.golang.org/go.uber.org/zap/@v/v1.28.0.zip#/module-0-v1.28.0.zip
# Module: go.uber.org/zap/exp@v0.3.0
#!RemoteAsset:  sha256:1a71ce6ea8df554dc002af9d18d6f1083a9b2782ee0c971b929314e86e8aebd3
Source1:        https://proxy.golang.org/go.uber.org/zap/exp/@v/v0.3.0.zip#/module-1-v0.3.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.19
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.uber.org/multierr)
BuildRequires:  go(go.yaml.in/yaml/v3)
Requires:       go(go.uber.org/multierr)

%description
Package zap provides fast, structured, leveled logging.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/go.uber.org/zap"
cp -a "module-0/go.uber.org/zap@v1.28.0/." "gopath/src/go.uber.org/zap/"
install -D -p -m 0644 "module-0/go.uber.org/zap@v1.28.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/go.uber.org/zap/exp"
cp -a "module-1/go.uber.org/zap/exp@v0.3.0/." "gopath/src/go.uber.org/zap/exp/"
install -D -p -m 0644 "module-1/go.uber.org/zap/exp@v0.3.0/LICENSE" "licenses/module-1/LICENSE"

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
# Tests fail due to benchmark
%{__go} test %{go_test_flags_default} "%{go_import_path}/..." || :

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
