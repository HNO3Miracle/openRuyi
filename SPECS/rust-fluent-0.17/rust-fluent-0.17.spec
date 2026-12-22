# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name fluent
%global full_version 0.17.0
%global pkgname fluent-0.17

Name:           rust-fluent-0.17
Version:        0.17.0
Release:        %autorelease
Summary:        Rust crate "fluent"
License:        Apache-2.0 OR MIT
URL:            https://www.projectfluent.org
#!RemoteAsset:  sha256:8137a6d5a2c50d6b0ebfcb9aaa91a28154e0a70605f112d30cb0cd4a78670477
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(fluent-bundle-0.16/default) >= 0.16.0
Requires:       crate(unic-langid-0.9/default) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "fluent"

%package     -n %{name}+fluent-pseudo
Summary:        Umbrella crate exposing the combined features of fluent-rs crates with additional convenience macros for Project Fluent, a localization system designed to unleash the entire expressive power of natural language translations - feature "fluent-pseudo"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(fluent-pseudo-0.3/default) >= 0.3.3
Provides:       crate(%{pkgname}/fluent-pseudo) = %{version}

%description -n %{name}+fluent-pseudo
This metapackage enables feature "fluent-pseudo" for the Rust fluent crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
