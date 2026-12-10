# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path go.uber.org/mock

%global go_submodules %{expand:
go.uber.org/mock 0.4.0
}

Name:           go-uber-mock
Version:        0.4.0
Release:        %autorelease
Summary:        Mocking framework for Go
License:        Apache-2.0
URL:            https://github.com/uber/mock
# Module: go.uber.org/mock@v0.4.0
#!RemoteAsset:  sha256:29c088ba1621e04fba8670e388e962f92c15f47cd45a63bf0e5decd6d5d63cd1
Source0:        https://proxy.golang.org/go.uber.org/mock/@v/v0.4.0.zip#/module-0-v0.4.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.20
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(golang.org/x/mod/modfile)
BuildRequires:  go(golang.org/x/tools/imports)
BuildRequires:  go(golang.org/x/tools/present)
Requires:       go(golang.org/x/tools/present)

%description
Gomock is a mocking framework for Go. It integrates with Go's built-in testing
package and includes the mockgen source generator.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/go.uber.org/mock"
cp -a "module-0/go.uber.org/mock@v0.4.0/." "gopath/src/go.uber.org/mock/"
install -D -p -m 0644 "module-0/go.uber.org/mock@v0.4.0/LICENSE" "licenses/module-0/LICENSE"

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
