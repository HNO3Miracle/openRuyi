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

# This package invokes a Docker image to regenerate protobuf test fixtures.
%global go_test_exclude github.com/open-telemetry/sig-profiling/otlp-bench/internal/otlpbuild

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
BuildRequires:  go-rpm-macros >= 0.4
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

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
