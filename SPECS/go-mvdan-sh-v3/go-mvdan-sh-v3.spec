# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  mvdan.cc/sh/v3

%global go_submodules %{expand:
mvdan.cc/sh/v3 3.14.1
}

Name:           go-mvdan-sh-v3
Version:        3.14.1
Release:        %autorelease
Summary:        Shell parser, formatter, and interpreter for Go
License:        BSD-3-Clause
URL:            https://github.com/mvdan/sh
# Module: mvdan.cc/sh/v3@v3.14.1
#!RemoteAsset:  sha256:744b518b28db4b256f88954b7f5461fe2d2822f6f5818b137887bf9713175e25
Source0:        https://proxy.golang.org/mvdan.cc/sh/v3/@v/v3.14.1.zip#/module-0-v3.14.1.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Preserve the development version fallback in GOPATH builds.
Patch2000:      2000-Report-devel-for-builds-without-a-module-version.patch
# OBS workers may lack /dev/ptmx or /dev/fd; skip only tests requiring those
# kernel-provided files while retaining the rest of the interpreter suite.
Patch2001:      2001-skip-unavailable-test-environments.patch

BuildRequires:  go >= 1.26.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/go-quicktest/qt)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/renameio/v2/maybe)
BuildRequires:  go(github.com/rogpeppe/go-internal/diff)
BuildRequires:  go(github.com/rogpeppe/go-internal/testscript)
BuildRequires:  go(golang.org/x/sys/unix)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(mvdan.cc/editorconfig)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(mvdan.cc/sh/v3) = 3.14.1

Requires:       go(golang.org/x/sys/unix)
Requires:       go(golang.org/x/term)

%description
This package parses, formats, and interprets POSIX shell, Bash, and mksh syntax
and supplies the libraries used by shfmt.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/mvdan.cc/sh/v3"
cp -a "module-0/mvdan.cc/sh/v3@v3.14.1/." "gopath/src/mvdan.cc/sh/v3/"
install -D -p -m 0644 "module-0/mvdan.cc/sh/v3@v3.14.1/LICENSE" "licenses/module-0/LICENSE"

patch -p1 -d "gopath/src/mvdan.cc/sh/v3" < "%{PATCH2000}"
patch -p1 -d "gopath/src/mvdan.cc/sh/v3" < "%{PATCH2001}"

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
# moreinterp is an independently versioned module outside the sh/v3 module.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'mvdan\.cc/sh/v3/moreinterp.*|mvdan\.cc/sh/moreinterp.*/v3')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
