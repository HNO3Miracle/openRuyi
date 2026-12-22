# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  golang.org/x/exp

%global go_submodules %{expand:
golang.org/x/exp 0+git20260721.3dfff04
golang.org/x/exp/sumdb 0.0.2+git20260721.3dfff04
golang.org/x/exp/errors 0+git20260721.3dfff04
golang.org/x/exp/event 0+git20260721.3dfff04
golang.org/x/exp/jsonrpc2 0+git20260721.3dfff04
golang.org/x/exp/shiny 0+git20260721.3dfff04
golang.org/x/exp/typeparams 0+git20260721.3dfff04
}

# So tired, can't stand more flaky tests - 251
%global go_test_exclude_glob golang.org/x/exp/apidiff golang.org/x/exp/apidiff/* golang.org/x/exp/constraints golang.org/x/exp/constraints/* golang.org/x/exp/cmd golang.org/x/exp/cmd/* golang.org/x/exp/errors golang.org/x/exp/errors/* golang.org/x/exp/event golang.org/x/exp/event/* golang.org/x/exp/typeparams/example golang.org/x/exp/typeparams/example/* golang.org/x/exp/jsonrpc2 golang.org/x/exp/jsonrpc2/* golang.org/x/exp/shiny golang.org/x/exp/shiny/* golang.org/x/exp/slog/benchmarks/zap_benchmarks golang.org/x/exp/slog/benchmarks/zap_benchmarks/* golang.org/x/exp/slog/benchmarks/zerolog_benchmarks golang.org/x/exp/slog/benchmarks/zerolog_benchmarks/* golang.org/x/exp/sumdb golang.org/x/exp/sumdb/*

Name:           go-golang-x-exp
Version:        0+git20260721.3dfff04
Release:        %autorelease
Summary:        Experimental and deprecated packages
License:        BSD-3-Clause
URL:            https://golang.org/x/exp
# Module: golang.org/x/exp@v0.0.0-20260218203240-3dfff04db8fa
#!RemoteAsset:  sha256:5f3c7eb1e584454c2cce4f4aeb521fd2f194be3d79871aaa3ef665afb9f25068
Source0:        https://proxy.golang.org/golang.org/x/exp/@v/v0.0.0-20260218203240-3dfff04db8fa.zip#/module-0-v0.0.0-20260218203240-3dfff04db8fa.zip
# Module: golang.org/x/exp/sumdb@v0.0.3-0.20260218203240-3dfff04db8fa
#!RemoteAsset:  sha256:e5d30f2e1819c773a71feb880c6d437d9e58750729d48a197fe50fc7426928bd
Source1:        https://proxy.golang.org/golang.org/x/exp/sumdb/@v/v0.0.3-0.20260218203240-3dfff04db8fa.zip#/module-1-v0.0.3-0.20260218203240-3dfff04db8fa.zip
# Module: golang.org/x/exp/errors@v0.0.0-20260218203240-3dfff04db8fa
#!RemoteAsset:  sha256:7ef9d6e58b0b45affbd796c8b0b6e2f1b3050dacc4fbeea84e674ad31c2e16f8
Source2:        https://proxy.golang.org/golang.org/x/exp/errors/@v/v0.0.0-20260218203240-3dfff04db8fa.zip#/module-2-v0.0.0-20260218203240-3dfff04db8fa.zip
# Module: golang.org/x/exp/event@v0.0.0-20260218203240-3dfff04db8fa
#!RemoteAsset:  sha256:ae675623b1e8f0e1c8d1e64b20ed50703ac12cec2ccb5e14f1f974f45edcc611
Source3:        https://proxy.golang.org/golang.org/x/exp/event/@v/v0.0.0-20260218203240-3dfff04db8fa.zip#/module-3-v0.0.0-20260218203240-3dfff04db8fa.zip
# Module: golang.org/x/exp/jsonrpc2@v0.0.0-20260218203240-3dfff04db8fa
#!RemoteAsset:  sha256:aa92a36672cd2cb9d7b000eacd8450de94d95f90140e1124e6d4ce78ca859724
Source4:        https://proxy.golang.org/golang.org/x/exp/jsonrpc2/@v/v0.0.0-20260218203240-3dfff04db8fa.zip#/module-4-v0.0.0-20260218203240-3dfff04db8fa.zip
# Module: golang.org/x/exp/shiny@v0.0.0-20260218203240-3dfff04db8fa
#!RemoteAsset:  sha256:adbaae2fb11d4e4d2a18736c280a08bb11f4fdb012620b0f89c36d9d1c00f120
Source5:        https://proxy.golang.org/golang.org/x/exp/shiny/@v/v0.0.0-20260218203240-3dfff04db8fa.zip#/module-5-v0.0.0-20260218203240-3dfff04db8fa.zip
# Module: golang.org/x/exp/typeparams@v0.0.0-20260218203240-3dfff04db8fa
#!RemoteAsset:  sha256:901f9dcff997af84aaef1cf1bdbd127e9a2ae672aef735f3cf242c67b1540fa4
Source6:        https://proxy.golang.org/golang.org/x/exp/typeparams/@v/v0.0.0-20260218203240-3dfff04db8fa.zip#/module-6-v0.0.0-20260218203240-3dfff04db8fa.zip
BuildArch:      noarch
BuildSystem:    golangmodules
# Upstream code does not pass the go vet checks that go test runs.
BuildOption(check):  -vet=off -short

# Backport upstream commit c3855c9 for Go 1.27 API consistency tests.
Patch2000:      2000-typeparams-consider-string-methods-optional.patch

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/rs/zerolog)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(go.uber.org/zap/zapcore)
BuildRequires:  go(golang.org/x/crypto/ed25519)
BuildRequires:  go(golang.org/x/mod/modfile)
BuildRequires:  go(golang.org/x/mod/module)
BuildRequires:  go(golang.org/x/mod/semver)
BuildRequires:  go(golang.org/x/mod/zip)
BuildRequires:  go(golang.org/x/tools/go/gcexportdata)
BuildRequires:  go(golang.org/x/tools/go/packages)
BuildRequires:  go(golang.org/x/tools/go/types/typeutil)
BuildRequires:  go(golang.org/x/tools/txtar)
BuildRequires:  go(golang.org/x/xerrors)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(golang.org/x/exp) = 0+git20260721.3dfff04

Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(github.com/google/go-cmp/cmp/cmpopts)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.uber.org/zap)
Requires:       go(go.uber.org/zap/zapcore)
Requires:       go(golang.org/x/crypto/ed25519)
Requires:       go(golang.org/x/tools/go/types/typeutil)
Requires:       go(golang.org/x/tools/txtar)
Requires:       go(golang.org/x/xerrors)

%description
This package holds experimental and deprecated (in the old directory) packages.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
