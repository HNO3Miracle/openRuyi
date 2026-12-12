# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/open-telemetry/sig-profiling

%global go_submodules %{expand:
github.com/open-telemetry/sig-profiling/otlp-bench 0+git20260819.2572075
github.com/open-telemetry/sig-profiling/profcheck 0+git20261213.2572075
}

Name:           go-github-open-telemetry-sig-profiling
Version:        0+git20260819.2572075
Release:        %autorelease
Summary:        OpenTelemetry profiling development tools
License:        Apache-2.0
URL:            https://github.com/open-telemetry/sig-profiling
# Module: github.com/open-telemetry/sig-profiling/otlp-bench@v0.0.0-20260520152054-2572075a475a
#!RemoteAsset:  sha256:9ac9e71c5262ace6178eff92e19d5ed56dce65bf11dbc62638f04991a2864fa4
Source0:        https://proxy.golang.org/github.com/open-telemetry/sig-profiling/otlp-bench/@v/v0.0.0-20260520152054-2572075a475a.zip#/module-0-v0.0.0-20260520152054-2572075a475a.zip
# Module: github.com/open-telemetry/sig-profiling/profcheck@v0.0.0-20260520152054-2572075a475a
#!RemoteAsset:  sha256:bac38e5fc05d6ff4f0f4a2036a6f9f747fcda6da0e9643b418ea64335fae64d7
Source1:        https://proxy.golang.org/github.com/open-telemetry/sig-profiling/profcheck/@v/v0.0.0-20260520152054-2572075a475a.zip#/module-1-v0.0.0-20260520152054-2572075a475a.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/urfave/cli/v3)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/common/v1)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/profiles/v1development)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/testing/protocmp)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/open-telemetry/sig-profiling/otlp-bench) = 0+git20260819.2572075

Requires:       go(go.opentelemetry.io/proto/otlp/profiles/v1development)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)

%description
This package contains the OpenTelemetry Profiling SIG's profile validation
and OTLP benchmarking tools from one repository snapshot.

# Test every nested module from the installed GOPATH dependency set.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/open-telemetry/sig-profiling/otlp-bench"
cp -a "module-0/github.com/open-telemetry/sig-profiling/otlp-bench@v0.0.0-20260520152054-2572075a475a/." "gopath/src/github.com/open-telemetry/sig-profiling/otlp-bench/"
install -D -p -m 0644 "module-0/github.com/open-telemetry/sig-profiling/otlp-bench@v0.0.0-20260520152054-2572075a475a/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/open-telemetry/sig-profiling/profcheck"
cp -a "module-1/github.com/open-telemetry/sig-profiling/profcheck@v0.0.0-20260520152054-2572075a475a/." "gopath/src/github.com/open-telemetry/sig-profiling/profcheck/"
install -D -p -m 0644 "module-1/github.com/open-telemetry/sig-profiling/profcheck@v0.0.0-20260520152054-2572075a475a/LICENSE" "licenses/module-1/LICENSE"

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
# This package invokes a Docker image to regenerate protobuf test fixtures.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/open-telemetry/sig-profiling/otlp-bench/internal/otlpbuild')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
