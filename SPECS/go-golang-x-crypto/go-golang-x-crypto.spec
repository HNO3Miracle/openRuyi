# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  golang.org/x/crypto

%global go_submodules %{expand:
golang.org/x/crypto 0.57.0
golang.org/x/crypto/x509roots/fallback 0+git20261213.3f62bf1
}

Name:           go-golang-x-crypto
Version:        0.57.0
Release:        %autorelease
Summary:        Go supplementary cryptography libraries
License:        BSD-3-Clause
URL:            https://golang.org/x/crypto
# Module: golang.org/x/crypto@v0.57.0
#!RemoteAsset:  sha256:856c916b92f1fc5b53983c04f6249f632f56c47ebc003bbcdfc503500dfb58b8
Source0:        https://proxy.golang.org/golang.org/x/crypto/@v/v0.57.0.zip#/module-0-v0.57.0.zip
# Module: golang.org/x/crypto/x509roots/fallback@v0.0.0-20260908180501-3f62bf119e84
#!RemoteAsset:  sha256:7fe98139d47e6123dd7f21caad9a519c77a61f4c3871a5e57a8e1700ece3747f
Source1:        https://proxy.golang.org/golang.org/x/crypto/x509roots/fallback/@v/v0.0.0-20260908180501-3f62bf119e84.zip#/module-1-v0.0.0-20260908180501-3f62bf119e84.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# TestWithPebble starts an external Pebble ACME server integration environment,
# which is not available in OBS.
# - HNO3Miracle
Patch2001:      2001-skip-pebble-integration-test.patch

BuildRequires:  go >= 1.26.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(golang.org/x/net/idna)
BuildRequires:  go(golang.org/x/sys/cpu)
BuildRequires:  go(golang.org/x/term)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(golang.org/x/crypto) = 0.57.0

Requires:       go(golang.org/x/net/idna)
Requires:       go(golang.org/x/sys/cpu)
Requires:       go(golang.org/x/term)

%description
This package provides cryptographic algorithms and protocols.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/golang.org/x/crypto"
cp -a "module-0/golang.org/x/crypto@v0.57.0/." "gopath/src/golang.org/x/crypto/"
install -D -p -m 0644 "module-0/golang.org/x/crypto@v0.57.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/golang.org/x/crypto/x509roots/fallback"
cp -a "module-1/golang.org/x/crypto/x509roots/fallback@v0.0.0-20260908180501-3f62bf119e84/." "gopath/src/golang.org/x/crypto/x509roots/fallback/"
install -D -p -m 0644 "module-1/golang.org/x/crypto/x509roots/fallback@v0.0.0-20260908180501-3f62bf119e84/LICENSE" "licenses/module-1/LICENSE"

patch -p1 -d "gopath/src/golang.org/x/crypto" < "%{PATCH2001}"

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
%{__go} test %{go_test_flags_default} -skip TestWithPebble "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
