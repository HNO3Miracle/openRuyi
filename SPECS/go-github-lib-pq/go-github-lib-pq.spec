# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/lib/pq

%global go_submodules %{expand:
github.com/lib/pq 1.12.3
}

Name:           go-github-lib-pq
Version:        1.12.3
Release:        %autorelease
Summary:        Go PostgreSQL driver for database/sql
License:        MIT
URL:            https://github.com/lib/pq
# Module: github.com/lib/pq@v1.12.3
#!RemoteAsset:  sha256:fef0e04c63badcfba51272ecfa1d555e393ae53901c5834e9e0b5aa39e5e151e
Source0:        https://proxy.golang.org/github.com/lib/pq/@v/v1.12.3.zip#/module-0-v1.12.3.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.21
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
pq is a Go PostgreSQL driver for database/sql.

All maintained versions of PostgreSQL are supported. Older versions may work, but this is not tested.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/lib/pq"
cp -a "module-0/github.com/lib/pq@v1.12.3/." "gopath/src/github.com/lib/pq/"
install -D -p -m 0644 "module-0/github.com/lib/pq@v1.12.3/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/lib/pq@v1.12.3/notice.go" "licenses/module-0/notice.go"
install -D -p -m 0644 "module-0/github.com/lib/pq@v1.12.3/notice_test.go" "licenses/module-0/notice_test.go"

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
# These packages require a running local PostgreSQL server; OBS has none:
# pqtest.MustDB: dial tcp [::1]:5432: connect: connection refused
# TODO: kerberos require additional dependencies - Julian
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/lib/pq|github\.com/lib/pq/auth/kerberos|github\.com/lib/pq/hstore|github\.com/lib/pq/internal/pqtest|github\.com/lib/pq/internal/pqtime')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
