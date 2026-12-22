# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-xml
%global full_version 0.60.13
%global pkgname aws-smithy-xml-0.60

Name:           rust-aws-smithy-xml-0.60
Version:        0.60.13
Release:        %autorelease
Summary:        Rust crate "aws-smithy-xml"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:11b2f670422ff42bf7065031e72b45bc52a3508bd089f743ea90731ca2b6ea57
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(xmlparser-0.13/default) >= 0.13.5

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-xml"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
