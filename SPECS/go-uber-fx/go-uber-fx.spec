# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  go.uber.org/fx

%global go_submodules %{expand:
go.uber.org/fx 1.24.0
}

Name:           go-uber-fx
Version:        1.24.0
Release:        %autorelease
Summary:        Dependency injection framework for Go applications
License:        MIT
URL:            https://github.com/uber-go/fx
# Module: go.uber.org/fx@v1.24.0
#!RemoteAsset:  sha256:f3727f2809367a9eea115cda49cfaec6d79b4c24c29930950c68c806f779bd39
Source0:        https://proxy.golang.org/go.uber.org/fx/@v/v1.24.0.zip#/module-0-v1.24.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Go compiler closure suffixes differ between releases; keep checking frame
# origin and source lines without requiring an implementation-specific name.
Patch2000:      2000-avoid-compiler-specific-nested-function-names.patch

BuildRequires:  go >= 1.22
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.uber.org/dig)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.uber.org/multierr)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(go.uber.org/zap/zapcore)
BuildRequires:  go(go.uber.org/zap/zaptest)
BuildRequires:  go(go.uber.org/zap/zaptest/observer)
BuildRequires:  go(golang.org/x/sys/unix)

Requires:       go(go.uber.org/dig)
Requires:       go(go.uber.org/multierr)
Requires:       go(go.uber.org/zap)
Requires:       go(go.uber.org/zap/zapcore)
Requires:       go(golang.org/x/sys/unix)

%description
Fx is a dependency injection framework for assembling Go applications from
reusable, composable modules.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/go.uber.org/fx"
cp -a "module-0/go.uber.org/fx@v1.24.0/." "gopath/src/go.uber.org/fx/"
install -D -p -m 0644 "module-0/go.uber.org/fx@v1.24.0/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/go.uber.org/fx" < "%{PATCH2000}"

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
# Documentation server tests share port 8080 and must run sequentially.
%{__go} test %{go_test_flags_default} -p 1 "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
