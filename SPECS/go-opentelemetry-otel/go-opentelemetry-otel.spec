# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  go.opentelemetry.io/otel
# This noarch package contains Go source only. The riscv64 OBS worker's
# brp-remove-la-files crashes while scanning this tree, which cannot contain
# libtool archives.
%global __brp_remove_la_files %{nil}

%global go_submodules %{expand:
go.opentelemetry.io/otel 1.46.0
go.opentelemetry.io/otel/exporters/stdout/stdoutlog 0.22.0
go.opentelemetry.io/otel/exporters/stdout/stdoutmetric 1.46.0
go.opentelemetry.io/otel/exporters/stdout/stdouttrace 1.46.0
go.opentelemetry.io/otel/log 0.22.0
go.opentelemetry.io/otel/log/logtest 0.22.0
go.opentelemetry.io/otel/metric 1.46.0
go.opentelemetry.io/otel/metric/x 0.68.0
go.opentelemetry.io/otel/sdk 1.46.0
go.opentelemetry.io/otel/sdk/log 0.22.0
go.opentelemetry.io/otel/sdk/log/logtest 0.22.0
go.opentelemetry.io/otel/sdk/metric 1.46.0
go.opentelemetry.io/otel/trace 1.46.0
}

Name:           go-opentelemetry-otel
Version:        1.46.0
Release:        %autorelease
Summary:        OpenTelemetry API for Go
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-go
# Module: go.opentelemetry.io/otel@v1.46.0
#!RemoteAsset:  sha256:5f1b7d702ee2e6e41880ef279a6c7ecae78f7867f5b3e92a3a87828d472501a9
Source0:        https://proxy.golang.org/go.opentelemetry.io/otel/@v/v1.46.0.zip#/module-0-v1.46.0.zip
# Module: go.opentelemetry.io/otel/exporters/stdout/stdoutlog@v0.22.0
#!RemoteAsset:  sha256:616f5153a19eac990fbd903b25852f3c144c172ae5376413ab64f4a4de2a6341
Source1:        https://proxy.golang.org/go.opentelemetry.io/otel/exporters/stdout/stdoutlog/@v/v0.22.0.zip#/module-1-v0.22.0.zip
# Module: go.opentelemetry.io/otel/exporters/stdout/stdoutmetric@v1.46.0
#!RemoteAsset:  sha256:1245d1e6003d72f21710a7067ccc309cd0c590ac241865fee0f0aa91a18b7122
Source2:        https://proxy.golang.org/go.opentelemetry.io/otel/exporters/stdout/stdoutmetric/@v/v1.46.0.zip#/module-2-v1.46.0.zip
# Module: go.opentelemetry.io/otel/exporters/stdout/stdouttrace@v1.46.0
#!RemoteAsset:  sha256:5cda581e8fabf599c029f5813d8a2e934ac2bedc461f4645939b5c25c83c0d45
Source3:        https://proxy.golang.org/go.opentelemetry.io/otel/exporters/stdout/stdouttrace/@v/v1.46.0.zip#/module-3-v1.46.0.zip
# Module: go.opentelemetry.io/otel/log@v0.22.0
#!RemoteAsset:  sha256:dd02c0afbcf7851bc1e937731c27180e5f03eabba545f9609b89371ded369958
Source4:        https://proxy.golang.org/go.opentelemetry.io/otel/log/@v/v0.22.0.zip#/module-4-v0.22.0.zip
# Module: go.opentelemetry.io/otel/log/logtest@v0.22.0
#!RemoteAsset:  sha256:7989a572a258dc64f8b898c25fb27ff611f509b441909319ac88587283375195
Source5:        https://proxy.golang.org/go.opentelemetry.io/otel/log/logtest/@v/v0.22.0.zip#/module-5-v0.22.0.zip
# Module: go.opentelemetry.io/otel/metric@v1.46.0
#!RemoteAsset:  sha256:9dfefa696b083e8d923b4bb531e8c6d38328a1a859c69236434c0b2d36cfc4c4
Source6:        https://proxy.golang.org/go.opentelemetry.io/otel/metric/@v/v1.46.0.zip#/module-6-v1.46.0.zip
# Module: go.opentelemetry.io/otel/metric/x@v0.68.0
#!RemoteAsset:  sha256:ca2dce76fa28fa98bc04a573149526c7f3cda203707cb927b010ff77e231ebdd
Source7:        https://proxy.golang.org/go.opentelemetry.io/otel/metric/x/@v/v0.68.0.zip#/module-7-v0.68.0.zip
# Module: go.opentelemetry.io/otel/sdk@v1.46.0
#!RemoteAsset:  sha256:3b190b8bd3e596b4f8496a1842898207f21416345c3228ca133231199bbb3e05
Source8:        https://proxy.golang.org/go.opentelemetry.io/otel/sdk/@v/v1.46.0.zip#/module-8-v1.46.0.zip
# Module: go.opentelemetry.io/otel/sdk/log@v0.22.0
#!RemoteAsset:  sha256:ff6e54fbade3579982e44dddb23023857de97fa1f18b30523b20e664f1964f01
Source9:        https://proxy.golang.org/go.opentelemetry.io/otel/sdk/log/@v/v0.22.0.zip#/module-9-v0.22.0.zip
# Module: go.opentelemetry.io/otel/sdk/log/logtest@v0.22.0
#!RemoteAsset:  sha256:2a4bffc13471418b0534aae03484571fe98418e344adec9c8f42320fa8cc3f11
Source10:       https://proxy.golang.org/go.opentelemetry.io/otel/sdk/log/logtest/@v/v0.22.0.zip#/module-10-v0.22.0.zip
# Module: go.opentelemetry.io/otel/sdk/metric@v1.46.0
#!RemoteAsset:  sha256:df55dfb670650dc4e6ff2ac1e5e116e461bae85b4f11e3aff32c421fe492357c
Source11:       https://proxy.golang.org/go.opentelemetry.io/otel/sdk/metric/@v/v1.46.0.zip#/module-11-v1.46.0.zip
# Module: go.opentelemetry.io/otel/trace@v1.46.0
#!RemoteAsset:  sha256:00c882750676e787b00f1c0328d99ed7ad0546e19af86c7af546c1343481c25a
Source12:       https://proxy.golang.org/go.opentelemetry.io/otel/trace/@v/v1.46.0.zip#/module-12-v1.46.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-logr/logr/funcr)
BuildRequires:  go(github.com/go-logr/logr/testr)
BuildRequires:  go(github.com/go-logr/stdr)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/stretchr/testify/suite)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(golang.org/x/sys/unix)

Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/go-logr/stdr)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(github.com/google/go-cmp/cmp/cmpopts)
Requires:       go(github.com/google/uuid)
Requires:       go(go.opentelemetry.io/auto/sdk)
Requires:       go(golang.org/x/sys/unix)

%description
This package provides the core OpenTelemetry API module for Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/go.opentelemetry.io/otel"
cp -a "module-0/go.opentelemetry.io/otel@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/"
install -D -p -m 0644 "module-0/go.opentelemetry.io/otel@v1.46.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/go.opentelemetry.io/otel/exporters/stdout/stdoutlog"
cp -a "module-1/go.opentelemetry.io/otel/exporters/stdout/stdoutlog@v0.22.0/." "gopath/src/go.opentelemetry.io/otel/exporters/stdout/stdoutlog/"
install -D -p -m 0644 "module-1/go.opentelemetry.io/otel/exporters/stdout/stdoutlog@v0.22.0/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/go.opentelemetry.io/otel/exporters/stdout/stdoutmetric"
cp -a "module-2/go.opentelemetry.io/otel/exporters/stdout/stdoutmetric@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/exporters/stdout/stdoutmetric/"
install -D -p -m 0644 "module-2/go.opentelemetry.io/otel/exporters/stdout/stdoutmetric@v1.46.0/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/go.opentelemetry.io/otel/exporters/stdout/stdouttrace"
cp -a "module-3/go.opentelemetry.io/otel/exporters/stdout/stdouttrace@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/exporters/stdout/stdouttrace/"
install -D -p -m 0644 "module-3/go.opentelemetry.io/otel/exporters/stdout/stdouttrace@v1.46.0/LICENSE" "licenses/module-3/LICENSE"

unzip -q "%{SOURCE4}" -d module-4
mkdir -p "gopath/src/go.opentelemetry.io/otel/log"
cp -a "module-4/go.opentelemetry.io/otel/log@v0.22.0/." "gopath/src/go.opentelemetry.io/otel/log/"
install -D -p -m 0644 "module-4/go.opentelemetry.io/otel/log@v0.22.0/LICENSE" "licenses/module-4/LICENSE"

unzip -q "%{SOURCE5}" -d module-5
mkdir -p "gopath/src/go.opentelemetry.io/otel/log/logtest"
cp -a "module-5/go.opentelemetry.io/otel/log/logtest@v0.22.0/." "gopath/src/go.opentelemetry.io/otel/log/logtest/"
install -D -p -m 0644 "module-5/go.opentelemetry.io/otel/log/logtest@v0.22.0/LICENSE" "licenses/module-5/LICENSE"

unzip -q "%{SOURCE6}" -d module-6
mkdir -p "gopath/src/go.opentelemetry.io/otel/metric"
cp -a "module-6/go.opentelemetry.io/otel/metric@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/metric/"
install -D -p -m 0644 "module-6/go.opentelemetry.io/otel/metric@v1.46.0/LICENSE" "licenses/module-6/LICENSE"

unzip -q "%{SOURCE7}" -d module-7
mkdir -p "gopath/src/go.opentelemetry.io/otel/metric/x"
cp -a "module-7/go.opentelemetry.io/otel/metric/x@v0.68.0/." "gopath/src/go.opentelemetry.io/otel/metric/x/"
install -D -p -m 0644 "module-7/go.opentelemetry.io/otel/metric/x@v0.68.0/LICENSE" "licenses/module-7/LICENSE"

unzip -q "%{SOURCE8}" -d module-8
mkdir -p "gopath/src/go.opentelemetry.io/otel/sdk"
cp -a "module-8/go.opentelemetry.io/otel/sdk@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/sdk/"
install -D -p -m 0644 "module-8/go.opentelemetry.io/otel/sdk@v1.46.0/LICENSE" "licenses/module-8/LICENSE"

unzip -q "%{SOURCE9}" -d module-9
mkdir -p "gopath/src/go.opentelemetry.io/otel/sdk/log"
cp -a "module-9/go.opentelemetry.io/otel/sdk/log@v0.22.0/." "gopath/src/go.opentelemetry.io/otel/sdk/log/"
install -D -p -m 0644 "module-9/go.opentelemetry.io/otel/sdk/log@v0.22.0/LICENSE" "licenses/module-9/LICENSE"

unzip -q "%{SOURCE10}" -d module-10
mkdir -p "gopath/src/go.opentelemetry.io/otel/sdk/log/logtest"
cp -a "module-10/go.opentelemetry.io/otel/sdk/log/logtest@v0.22.0/." "gopath/src/go.opentelemetry.io/otel/sdk/log/logtest/"
install -D -p -m 0644 "module-10/go.opentelemetry.io/otel/sdk/log/logtest@v0.22.0/LICENSE" "licenses/module-10/LICENSE"

unzip -q "%{SOURCE11}" -d module-11
mkdir -p "gopath/src/go.opentelemetry.io/otel/sdk/metric"
cp -a "module-11/go.opentelemetry.io/otel/sdk/metric@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/sdk/metric/"
install -D -p -m 0644 "module-11/go.opentelemetry.io/otel/sdk/metric@v1.46.0/LICENSE" "licenses/module-11/LICENSE"

unzip -q "%{SOURCE12}" -d module-12
mkdir -p "gopath/src/go.opentelemetry.io/otel/trace"
cp -a "module-12/go.opentelemetry.io/otel/trace@v1.46.0/." "gopath/src/go.opentelemetry.io/otel/trace/"
install -D -p -m 0644 "module-12/go.opentelemetry.io/otel/trace@v1.46.0/LICENSE" "licenses/module-12/LICENSE"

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
# Go 1.27 vet rejects an errors.Is call in sdk/log tests.
%{__go} test %{go_test_flags_default} -vet=off "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
