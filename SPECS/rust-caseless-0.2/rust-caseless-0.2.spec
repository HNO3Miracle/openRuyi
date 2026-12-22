# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name caseless
%global full_version 0.2.2
%global pkgname caseless-0.2

Name:           rust-caseless-0.2
Version:        0.2.2
Release:        %autorelease
Summary:        Rust crate "caseless"
License:        MIT
URL:            https://github.com/unicode-rs/rust-caseless
#!RemoteAsset:  sha256:8b6fd507454086c8edfd769ca6ada439193cdb209c7681712ef6275cccbfe5d8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(unicode-normalization-0.1/default) >= 0.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "caseless"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
