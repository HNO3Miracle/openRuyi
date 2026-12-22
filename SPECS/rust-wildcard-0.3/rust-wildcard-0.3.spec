# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name wildcard
%global full_version 0.3.0
%global pkgname wildcard-0.3

Name:           rust-wildcard-0.3
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "wildcard"
License:        Apache-2.0
URL:            https://github.com/cloudflare/wildcard
#!RemoteAsset:  sha256:f9b0540e91e49de3817c314da0dd3bc518093ceacc6ea5327cb0e1eb073e5189
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(thiserror-2) >= 2.0.3

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/fatal-warnings) = %{version}

%description
Source code for takopackized Rust crate "wildcard"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
