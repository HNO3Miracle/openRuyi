# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-observability
%global full_version 0.2.6
%global pkgname aws-smithy-observability-0.2

Name:           rust-aws-smithy-observability-0.2
Version:        0.2.6
Release:        %autorelease
Summary:        Rust crate "aws-smithy-observability"
License:        Apache-2.0
URL:            https://github.com/awslabs/smithy-rs
#!RemoteAsset:  sha256:a06c2315d173edbf1920da8ba3a7189695827002e4c0fc961973ab1c54abca9c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.11.6

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-observability"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
