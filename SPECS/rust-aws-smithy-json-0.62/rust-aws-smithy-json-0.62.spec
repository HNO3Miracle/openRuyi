# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-json
%global full_version 0.62.7
%global pkgname aws-smithy-json-0.62

Name:           rust-aws-smithy-json-0.62
Version:        0.62.7
Release:        %autorelease
Summary:        Rust crate "aws-smithy-json"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:701a947f4797e52a911e114a898667c746c39feea467bbd1abd7b3721f702ffa
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.12.3
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.12.3
Requires:       crate(aws-smithy-schema-0.1/default) >= 0.1.0
Requires:       crate(aws-smithy-types-1/default) >= 1.4.9

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-json"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
