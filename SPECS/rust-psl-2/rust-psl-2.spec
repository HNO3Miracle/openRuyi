# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name psl
%global full_version 2.1.184
%global pkgname psl-2

Name:           rust-psl-2
Version:        2.1.184
Release:        %autorelease
Summary:        Rust crate "psl"
License:        MIT OR Apache-2.0
URL:            https://github.com/addr-rs/psl
#!RemoteAsset:  sha256:81dc6a90669f481b41cae3005c68efa36bef275b95aa9123a7af7f1c68c6e5b2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(psl-types-2/default) >= 2.0.11

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/helpers) = %{version}

%description
Source code for takopackized Rust crate "psl"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
