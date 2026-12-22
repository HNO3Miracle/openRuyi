# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name simple_asn1
%global full_version 0.6.4
%global pkgname simple-asn1-0.6

Name:           rust-simple-asn1-0.6
Version:        0.6.4
Release:        %autorelease
Summary:        Rust crate "simple_asn1"
License:        ISC
URL:            https://github.com/acw/simple_asn1
#!RemoteAsset:  sha256:0d585997b0ac10be3c5ee635f1bab02d512760d14b7c468801ac8a01d9ae5f1d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(num-bigint-0.4) >= 0.4.0
Requires:       crate(num-traits-0.2) >= 0.2.0
Requires:       crate(thiserror-2) >= 2.0.0
Requires:       crate(time-0.3/formatting) >= 0.3.47
Requires:       crate(time-0.3/macros) >= 0.3.47
Requires:       crate(time-0.3/parsing) >= 0.3.47

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "simple_asn1"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
