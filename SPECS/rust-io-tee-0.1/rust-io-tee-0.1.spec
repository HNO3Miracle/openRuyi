# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name io_tee
%global full_version 0.1.1
%global pkgname io-tee-0.1

Name:           rust-io-tee-0.1
Version:        0.1.1
Release:        %autorelease
Summary:        Rust crate "io_tee"
License:        MIT OR Apache-2.0
URL:            https://github.com/TheOnlyMrCat/io_tee
#!RemoteAsset:  sha256:4b3f7cef34251886990511df1c61443aa928499d598a9473929ab5a90a527304
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "io_tee"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
