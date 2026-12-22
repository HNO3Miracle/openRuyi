# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name thiserror-no-std
%global full_version 2.0.2
%global pkgname thiserror-no-std-2

Name:           rust-thiserror-no-std-2
Version:        2.0.2
Release:        %autorelease
Summary:        Rust crate "thiserror-no-std"
License:        MIT OR Apache-2.0
URL:            https://github.com/dtolnay/thiserror
#!RemoteAsset:  sha256:a3ad459d94dd517257cc96add8a43190ee620011bb6e6cdc82dafd97dfafafea
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(thiserror-impl-no-std-2/default) >= 2.0.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "thiserror-no-std"

%package     -n %{name}+std
Summary:        Derive(Error) - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(thiserror-impl-no-std-2/std) >= 2.0.2
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust thiserror-no-std crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
