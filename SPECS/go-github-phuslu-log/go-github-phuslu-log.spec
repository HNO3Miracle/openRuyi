# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/phuslu/log

%global go_submodules %{expand:
github.com/phuslu/log 1.0.128
}

Name:           go-github-phuslu-log
Version:        1.0.128
Release:        %autorelease
Summary:        Structured logging library for Go
License:        MIT
URL:            https://github.com/phuslu/log
# Module: github.com/phuslu/log@v1.0.128
#!RemoteAsset:  sha256:bbb5e9675a771a5cb5213a9e639c6d827cafa458593010c712bcf2160aa4d21b
Source0:        https://proxy.golang.org/github.com/phuslu/log/@v/v1.0.128.zip#/module-0-v1.0.128.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Keep the syslog test self-contained in restricted build environments.
# https://github.com/phuslu/log/pull/122
Patch0:         0001-use-local-udp-listener-for-syslog-tests.patch
# Select the matching output when stale rotated files are present.
Patch2000:      2000-select-the-matching-file-writer-output.patch

BuildRequires:  go >= 1.18
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
Phuslu log provides high-performance structured logging, console and rotating
file writers, and standard-library logging integration.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/phuslu/log"
cp -a "module-0/github.com/phuslu/log@v1.0.128/." "gopath/src/github.com/phuslu/log/"
install -D -p -m 0644 "module-0/github.com/phuslu/log@v1.0.128/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/github.com/phuslu/log" < "%{PATCH0}"
patch -p1 -d "gopath/src/github.com/phuslu/log" < "%{PATCH2000}"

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
