# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/elastic/go-freelru

%global go_submodules %{expand:
github.com/elastic/go-freelru 0.16.0
}

Name:           go-github-elastic-go-freelru
Version:        0.16.0
Release:        %autorelease
Summary:        Low-overhead generic LRU cache for Go
License:        Apache-2.0
URL:            https://github.com/elastic/go-freelru
# Module: github.com/elastic/go-freelru@v0.16.0
#!RemoteAsset:  sha256:405e448df77f014217ed8e532a1accf0f41892b4c9f8c7a5585dfc4d122bafc9
Source0:        https://proxy.golang.org/github.com/elastic/go-freelru/@v/v0.16.0.zip#/module-0-v0.16.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.18
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
FreeLRU provides generic single-threaded, synchronized, and sharded LRU
caches designed to avoid garbage collector overhead.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/elastic/go-freelru"
cp -a "module-0/github.com/elastic/go-freelru@v0.16.0/." "gopath/src/github.com/elastic/go-freelru/"
install -D -p -m 0644 "module-0/github.com/elastic/go-freelru@v0.16.0/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/elastic/go-freelru@v0.16.0/NOTICE" "licenses/module-0/NOTICE"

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
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/elastic/go-freelru/bench')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
