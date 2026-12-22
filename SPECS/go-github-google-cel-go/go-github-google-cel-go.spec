# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/google/cel-go

%global go_submodules %{expand:
github.com/google/cel-go 0.30.0
github.com/google/cel-go/policy 0.31.0
github.com/google/cel-go/repl 0.31.0
github.com/google/cel-go/tools 0.31.0
}

# These packages require stable timing, Bazel runfiles, or pre-Go 1.26 output.
%global go_test_exclude github.com/google/cel-go/cel github.com/google/cel-go/conformance/policy github.com/google/cel-go/ext

Name:           go-github-google-cel-go
Version:        0.30.0
Release:        %autorelease
Summary:        Common Expression Language implementation for Go
License:        Apache-2.0
URL:            https://github.com/google/cel-go
# Module: github.com/google/cel-go@v0.30.0
#!RemoteAsset:  sha256:3dbdb3d50b4388f9d8ccd420c168db8d5dc9f333ea5251309e4783bbb47f8620
Source0:        https://proxy.golang.org/github.com/google/cel-go/@v/v0.30.0.zip#/module-0-v0.30.0.zip
# Module: github.com/google/cel-go/policy@v0.31.0
#!RemoteAsset:  sha256:6c4529106a0ca1f4854ef674c5200faaad8283a8182d88f4210f2855f1541bfa
Source1:        https://proxy.golang.org/github.com/google/cel-go/policy/@v/v0.31.0.zip#/module-1-v0.31.0.zip
# Module: github.com/google/cel-go/repl@v0.31.0
#!RemoteAsset:  sha256:40a7d4856c438b16819a4170130a33cecf4739eca0996101b9670d3512c777d4
Source2:        https://proxy.golang.org/github.com/google/cel-go/repl/@v/v0.31.0.zip#/module-2-v0.31.0.zip
# Module: github.com/google/cel-go/tools@v0.31.0
#!RemoteAsset:  sha256:13a84fb1dd2cee16119d58907b0d2a688a01e883ec3b815c669573498b1ae45b
Source3:        https://proxy.golang.org/github.com/google/cel-go/tools/@v/v0.31.0.zip#/module-3-v0.31.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules
# Upstream code does not pass the go vet checks that go test runs.
BuildOption(check):  -vet=off

BuildRequires:  go >= 1.23.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  tzdata
BuildRequires:  go(cel.dev/expr)
BuildRequires:  go(cel.dev/expr/conformance)
BuildRequires:  go(cel.dev/expr/conformance/proto2)
BuildRequires:  go(cel.dev/expr/conformance/proto3)
BuildRequires:  go(cel.dev/expr/conformance/test)
BuildRequires:  go(github.com/antlr4-go/antlr/v4)
BuildRequires:  go(github.com/chzyer/readline)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/text/language)
BuildRequires:  go(golang.org/x/text/message)
BuildRequires:  go(google.golang.org/genproto/googleapis/api/expr/v1alpha1)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc/context/attribute_context)
BuildRequires:  go(google.golang.org/protobuf/encoding/protojson)
BuildRequires:  go(google.golang.org/protobuf/encoding/prototext)
BuildRequires:  go(google.golang.org/protobuf/encoding/protowire)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protodesc)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoregistry)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/testing/protocmp)
BuildRequires:  go(google.golang.org/protobuf/types/descriptorpb)
BuildRequires:  go(google.golang.org/protobuf/types/dynamicpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/anypb)
BuildRequires:  go(google.golang.org/protobuf/types/known/durationpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/emptypb)
BuildRequires:  go(google.golang.org/protobuf/types/known/structpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/timestamppb)
BuildRequires:  go(google.golang.org/protobuf/types/known/wrapperspb)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/google/cel-go) = 0.30.0
Provides:       go(github.com/google/cel-go/tools) = 0.31.0

Requires:       go(cel.dev/expr)
Requires:       go(cel.dev/expr/conformance)
Requires:       go(cel.dev/expr/conformance/proto2)
Requires:       go(cel.dev/expr/conformance/proto3)
Requires:       go(cel.dev/expr/conformance/test)
Requires:       go(github.com/antlr4-go/antlr/v4)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/text/language)
Requires:       go(golang.org/x/text/message)
Requires:       go(google.golang.org/genproto/googleapis/api/expr/v1alpha1)
Requires:       go(google.golang.org/genproto/googleapis/rpc/context/attribute_context)
Requires:       go(google.golang.org/protobuf/encoding/protojson)
Requires:       go(google.golang.org/protobuf/encoding/prototext)
Requires:       go(google.golang.org/protobuf/encoding/protowire)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protodesc)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/reflect/protoregistry)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)
Requires:       go(google.golang.org/protobuf/testing/protocmp)
Requires:       go(google.golang.org/protobuf/types/descriptorpb)
Requires:       go(google.golang.org/protobuf/types/dynamicpb)
Requires:       go(google.golang.org/protobuf/types/known/anypb)
Requires:       go(google.golang.org/protobuf/types/known/durationpb)
Requires:       go(google.golang.org/protobuf/types/known/emptypb)
Requires:       go(google.golang.org/protobuf/types/known/structpb)
Requires:       go(google.golang.org/protobuf/types/known/timestamppb)
Requires:       go(google.golang.org/protobuf/types/known/wrapperspb)

%description
CEL-Go implements the Common Expression Language for safe, portable, and
non-Turing-complete expression evaluation in Go applications.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
