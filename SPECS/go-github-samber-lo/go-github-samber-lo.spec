# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/samber/lo

%global go_submodules %{expand:
github.com/samber/lo 1.53.0
github.com/samber/lo/exp/simd 0+git20261213.cf6fb4f
}

Name:           go-github-samber-lo
Version:        1.53.0
Release:        %autorelease
Summary:        Generic collection utilities for Go
License:        MIT
URL:            https://github.com/samber/lo
# Module: github.com/samber/lo@v1.53.0
#!RemoteAsset:  sha256:4969cf0094a1736a16ca0f89c42dea92369ba0ebacdbd9b22f1299ff7fe1f579
Source0:        https://proxy.golang.org/github.com/samber/lo/@v/v1.53.0.zip#/module-0-v1.53.0.zip
# Module: github.com/samber/lo/exp/simd@v0.0.0-20260302151024-cf6fb4f9b08c
#!RemoteAsset:  sha256:155873432520bd0ffb8168134145d4fbd7dc6bd97505750ba677f9b684299780
Source1:        https://proxy.golang.org/github.com/samber/lo/exp/simd/@v/v0.0.0-20260302151024-cf6fb4f9b08c.zip#/module-1-v0.0.0-20260302151024-cf6fb4f9b08c.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Restore test helpers omitted from the v1.53.0 release tag.
Patch2000:      2000-test-restore-helpers-required-by-examples.patch
# Avoid a timing-sensitive exact duration in the retry example output.
Patch2001:      2001-make-retry-example-timing-independent.patch

BuildRequires:  go >= 1.18
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(golang.org/x/text/cases)
BuildRequires:  go(golang.org/x/text/language)

Requires:       go(golang.org/x/text/cases)
Requires:       go(golang.org/x/text/language)

%description
Lo provides generic helpers for slices, maps, strings, channels, and functions
in a Lodash-style Go library.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/samber/lo"
cp -a "module-0/github.com/samber/lo@v1.53.0/." "gopath/src/github.com/samber/lo/"
install -D -p -m 0644 "module-0/github.com/samber/lo@v1.53.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/samber/lo/exp/simd"
cp -a "module-1/github.com/samber/lo/exp/simd@v0.0.0-20260302151024-cf6fb4f9b08c/." "gopath/src/github.com/samber/lo/exp/simd/"
install -D -p -m 0644 "module-1/github.com/samber/lo/exp/simd@v0.0.0-20260302151024-cf6fb4f9b08c/LICENSE" "licenses/module-1/LICENSE"

patch -p1 -d "gopath/src/github.com/samber/lo" < "%{PATCH2000}"
patch -p1 -d "gopath/src/github.com/samber/lo" < "%{PATCH2001}"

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
