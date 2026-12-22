# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  go.opentelemetry.io/proto

%global go_submodules %{expand:
go.opentelemetry.io/proto 1.10.0
go.opentelemetry.io/proto/otlp 1.10.0
go.opentelemetry.io/proto/otlp/collector/profiles/v1development 0.3.0
go.opentelemetry.io/proto/otlp/profiles/v1development 0.3.0
go.opentelemetry.io/proto/slim/otlp 1.10.0
go.opentelemetry.io/proto/slim/otlp/collector/profiles/v1development 0.3.0
go.opentelemetry.io/proto/slim/otlp/profiles/v1development 0.3.0
}

Name:           go-opentelemetry-proto
Version:        1.10.0
Release:        %autorelease
Summary:        Generated code for OpenTelemetry protobuf data model
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-proto-go
# Module: go.opentelemetry.io/proto@v1.10.0
#!RemoteAsset:  sha256:306d104cebec37f02d67f4ca5e9da5f9b03429d804eadd98893d4aeb01227139
Source0:        https://proxy.golang.org/go.opentelemetry.io/proto/@v/v1.10.0.zip#/module-0-v1.10.0.zip
# Module: go.opentelemetry.io/proto/otlp@v1.10.0
#!RemoteAsset:  sha256:199278343f9a66953023278601384dbc9f42896c2e0581bfbd65bd5f044a9a66
Source1:        https://proxy.golang.org/go.opentelemetry.io/proto/otlp/@v/v1.10.0.zip#/module-1-v1.10.0.zip
# Module: go.opentelemetry.io/proto/otlp/collector/profiles/v1development@v0.3.0
#!RemoteAsset:  sha256:693b24c9c316bdf6d1ca7a6e329832a6da40124117a8b799740d81bdee42e312
Source2:        https://proxy.golang.org/go.opentelemetry.io/proto/otlp/collector/profiles/v1development/@v/v0.3.0.zip#/module-2-v0.3.0.zip
# Module: go.opentelemetry.io/proto/otlp/profiles/v1development@v0.3.0
#!RemoteAsset:  sha256:b7d5661cd8ebe454d48926d4442e67c3a88d61516cbd5d4400a34e8cb5ad9259
Source3:        https://proxy.golang.org/go.opentelemetry.io/proto/otlp/profiles/v1development/@v/v0.3.0.zip#/module-3-v0.3.0.zip
# Module: go.opentelemetry.io/proto/slim/otlp@v1.10.0
#!RemoteAsset:  sha256:c21349f3c29a35b0a48d6d6bd5ccfc64b611e6ef737921b264c10d623eae5b74
Source4:        https://proxy.golang.org/go.opentelemetry.io/proto/slim/otlp/@v/v1.10.0.zip#/module-4-v1.10.0.zip
# Module: go.opentelemetry.io/proto/slim/otlp/collector/profiles/v1development@v0.3.0
#!RemoteAsset:  sha256:b5e78fd43b479e46f59e42caa6b21663d54f95c8072a08cc1cf58fe6e7007cad
Source5:        https://proxy.golang.org/go.opentelemetry.io/proto/slim/otlp/collector/profiles/v1development/@v/v0.3.0.zip#/module-5-v0.3.0.zip
# Module: go.opentelemetry.io/proto/slim/otlp/profiles/v1development@v0.3.0
#!RemoteAsset:  sha256:43e08ddd6ecca9232d6f66e387f3ede11cc82b3163cd20c0f6ca3a31ec623226
Source6:        https://proxy.golang.org/go.opentelemetry.io/proto/slim/otlp/profiles/v1development/@v/v0.3.0.zip#/module-6-v0.3.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.24.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/grpc-ecosystem/grpc-gateway/v2/runtime)
BuildRequires:  go(github.com/grpc-ecosystem/grpc-gateway/v2/utilities)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/grpclog)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(go.opentelemetry.io/proto) = 1.10.0
Provides:       go(go.opentelemetry.io/proto/otlp) = 1.10.0
Provides:       go(go.opentelemetry.io/proto/slim/otlp) = 1.10.0

Requires:       go(github.com/grpc-ecosystem/grpc-gateway/v2/runtime)
Requires:       go(github.com/grpc-ecosystem/grpc-gateway/v2/utilities)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/grpclog)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)

%description
Generated Go code for the OpenTelemetry protobuf data model.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
