# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name opentelemetry-semantic-conventions
%global full_version 0.31.0
%global pkgname opentelemetry-semantic-conventions-0.31

Name:           rust-opentelemetry-semantic-conventions-0.31
Version:        0.31.0
Release:        %autorelease
Summary:        Rust crate "opentelemetry-semantic-conventions"
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-rust/tree/main/opentelemetry-semantic-conventions
#!RemoteAsset:  sha256:e62e29dfe041afb8ed2a6c9737ab57db4907285d999ef8ad3a59092a36bdc846
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/semconv-experimental) = %{version}

%description
Source code for takopackized Rust crate "opentelemetry-semantic-conventions"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
