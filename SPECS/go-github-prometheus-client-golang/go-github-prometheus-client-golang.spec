# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/prometheus/client_golang

%global go_submodules %{expand:
github.com/prometheus/client_golang 1.23.2+git20260717.78262a7
github.com/prometheus/client_golang/exp 0+git20261213.78262a7
}

Name:           go-github-prometheus-client-golang
Version:        1.23.2+git20260717.78262a7
Release:        %autorelease
Summary:        Prometheus instrumentation library for Go applications
License:        Apache-2.0
URL:            https://github.com/prometheus/client_golang
# Module: github.com/prometheus/client_golang@v1.23.3-0.20260716094704-78262a77b899
#!RemoteAsset:  sha256:9e1f8b516852d2193a6c195d0526399216cb60e703a8e77118bc5b7d2013f35a
Source0:        https://proxy.golang.org/github.com/prometheus/client_golang/@v/v1.23.3-0.20260716094704-78262a77b899.zip#/module-0-v1.23.3-0.20260716094704-78262a77b899.zip
# Module: github.com/prometheus/client_golang/exp@v0.0.0-20260716094704-78262a77b899
#!RemoteAsset:  sha256:27d94b6b1a423ab88c3f4cb5adbd32945d6c485d223cbe9aa46bfdfe041cd6b2
Source1:        https://proxy.golang.org/github.com/prometheus/client_golang/exp/@v/v0.0.0-20260716094704-78262a77b899.zip#/module-1-v0.0.0-20260716094704-78262a77b899.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 collector fixtures only; retain the current client API.
# https://github.com/prometheus/client_golang/commit/57bb367da472cadc62ac8210c55ea2cd83143e5c
Patch1000:      1000-Update-Go-Collector-metrics-for-new-Go-version-2095.patch
# Update the fixtures for runtime metrics added in Go security releases.
# https://github.com/prometheus/client_golang/commit/dc77e03d34b019228e68a97d37d7a3c0ba076628
Patch1001:      1001-tests-update-runtime-metrics-for-Go-security-releases.patch

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/beorn7/perks/quantile)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/json-iterator/go)
BuildRequires:  go(github.com/klauspost/compress/snappy)
BuildRequires:  go(github.com/klauspost/compress/zstd)
BuildRequires:  go(github.com/kylelemons/godebug/diff)
BuildRequires:  go(github.com/prometheus/client_model/go)
BuildRequires:  go(github.com/prometheus/common/config)
BuildRequires:  go(github.com/prometheus/common/expfmt)
BuildRequires:  go(github.com/prometheus/common/model)
BuildRequires:  go(github.com/prometheus/common/version)
BuildRequires:  go(github.com/prometheus/procfs)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(google.golang.org/protobuf/encoding/protojson)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/testing/protocmp)
BuildRequires:  go(google.golang.org/protobuf/types/known/timestamppb)
BuildRequires:  go(gopkg.in/yaml.v2)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/prometheus/client_golang) = 1.23.2+git20260717.78262a7

Requires:       go(github.com/beorn7/perks/quantile)
Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/json-iterator/go)
Requires:       go(github.com/klauspost/compress/snappy)
Requires:       go(github.com/klauspost/compress/zstd)
Requires:       go(github.com/kylelemons/godebug/diff)
Requires:       go(github.com/prometheus/client_model/go)
Requires:       go(github.com/prometheus/common/expfmt)
Requires:       go(github.com/prometheus/common/model)
Requires:       go(github.com/prometheus/common/version)
Requires:       go(github.com/prometheus/procfs)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)
Requires:       go(google.golang.org/protobuf/types/known/timestamppb)
Requires:       go(gopkg.in/yaml.v2)

%description
This is the Go (http://golang.org) client library for Prometheus
(http://prometheus.io). It has two separate parts, one for instrumenting
application code, and one for creating clients that talk to the
Prometheus HTTP API.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/prometheus/client_golang"
cp -a "module-0/github.com/prometheus/client_golang@v1.23.3-0.20260716094704-78262a77b899/." "gopath/src/github.com/prometheus/client_golang/"
install -D -p -m 0644 "module-0/github.com/prometheus/client_golang@v1.23.3-0.20260716094704-78262a77b899/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/prometheus/client_golang@v1.23.3-0.20260716094704-78262a77b899/NOTICE" "licenses/module-0/NOTICE"
install -D -p -m 0644 "module-0/github.com/prometheus/client_golang@v1.23.3-0.20260716094704-78262a77b899/internal/github.com/golang/gddo/LICENSE" "licenses/module-0/internal/github.com/golang/gddo/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/prometheus/client_golang/exp"
cp -a "module-1/github.com/prometheus/client_golang/exp@v0.0.0-20260716094704-78262a77b899/." "gopath/src/github.com/prometheus/client_golang/exp/"
install -D -p -m 0644 "module-1/github.com/prometheus/client_golang/exp@v0.0.0-20260716094704-78262a77b899/LICENSE" "licenses/module-1/LICENSE"

patch -p1 -d "gopath/src/github.com/prometheus/client_golang" < "%{PATCH1000}"
patch -p1 -d "gopath/src/github.com/prometheus/client_golang" < "%{PATCH1001}"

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
# These are sample code, so no need for testing - 251
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/prometheus/client_golang/tutorials.*|github\.com/prometheus/client_golang/examples.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
